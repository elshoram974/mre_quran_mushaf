"""Compare every quran-svg page with the KFGQPC master (.ai = PDF) page.

usage: verify.py <ai.zip> <svg.zip> <out.csv> <diffdir>
"""
import csv, io, re, sys, zipfile
from multiprocessing import Pool
import fitz, numpy as np

SC = 2.0
AI, SVG, OUT, DIFF = sys.argv[1:5]


def ink(pix):
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)
    return a[..., :3].min(-1) < 128


def dil(m, r=2):
    out = m.copy()
    for a in range(-r, r + 1):
        for b in range(-r, r + 1):
            out |= np.roll(np.roll(m, a, 0), b, 1)
    return out


def shift_by_fft(w, o):
    h, wd = w.shape[0] + o.shape[0], w.shape[1] + o.shape[1]
    fw = np.fft.rfft2(w.astype(np.float32), (h, wd))
    fo = np.fft.rfft2(o.astype(np.float32), (h, wd))
    c = np.fft.irfft2(fw * np.conj(fo), (h, wd))
    dy, dx = np.unravel_index(np.argmax(c), c.shape)
    if dy > h // 2: dy -= h
    if dx > wd // 2: dx -= wd
    return int(dx), int(dy)


def place(o, shape, dx, dy):
    c = np.zeros(shape, bool)
    ys, xs = max(0, dy), max(0, dx)
    ye, xe = min(shape[0], o.shape[0] + dy), min(shape[1], o.shape[1] + dx)
    if ye > ys and xe > xs:
        c[ys:ye, xs:xe] = o[ys - dy:ye - dy, xs - dx:xe - dx]
    return c


def one(n):
    ai = zipfile.ZipFile(AI); sv = zipfile.ZipFile(SVG)
    an = [x for x in ai.namelist() if re.search(r'(^|/)0*%d_' % n, x) and x.lower().endswith('.ai')]
    sn = [x for x in sv.namelist() if re.search(r'(^|/)%03d\.svg$' % n, x)]
    if len(an) != 1 or len(sn) != 1:
        return [n, 'missing', len(an), len(sn), '', '', '', '']
    svg = sv.read(sn[0])
    m = re.search(rb'matrix\(([-\d.]+)', svg)
    scale = abs(float(m.group(1))) if m else 1.3333
    w = ink(fitz.open(stream=svg, filetype='svg')[0].get_pixmap(matrix=fitz.Matrix(SC, SC), alpha=False))
    k = SC * scale
    o = ink(fitz.open(stream=ai.read(an[0]), filetype='pdf')[0].get_pixmap(matrix=fitz.Matrix(k, k), alpha=False))
    dx, dy = shift_by_fft(w, o)
    c = place(o, w.shape, dx, dy)
    only_w = w & ~dil(c)
    only_o = c & ~dil(w)
    fw, fo = only_w.sum() / max(1, w.sum()), only_o.sum() / max(1, c.sum())
    if fo > 0.002 or fw > 0.08:
        img = np.full(w.shape + (3,), 255, np.uint8)
        img[w & c] = (180, 180, 180); img[only_w] = (220, 0, 0); img[only_o] = (0, 0, 220)
        fitz.Pixmap(fitz.csRGB, w.shape[1], w.shape[0], img.tobytes(), False).save(f'{DIFF}/{n:03d}.png')
    return [n, 'ok', int(w.sum()), int(c.sum()), f'{fw:.5f}', f'{fo:.5f}', dx, dy]


if __name__ == '__main__':
    with Pool(8) as p:
        rows = p.map(one, range(1, 605), chunksize=4)
    with open(OUT, 'w', newline='') as f:
        csv.writer(f).writerows([['page', 'status', 'svg_ink', 'official_ink', 'svg_only', 'official_only', 'dx', 'dy']] + rows)
    bad = [r for r in rows if r[1] != 'ok' or float(r[5]) > 0.002 or float(r[4]) > 0.08]
    print(OUT, 'pages', len(rows), 'flagged', len(bad), [r[0] for r in bad][:40])
    print('max official_only', max(float(r[5]) for r in rows if r[1] == 'ok'),
          'max svg_only', max(float(r[4]) for r in rows if r[1] == 'ok'))
