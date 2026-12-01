# Verification: every page against the Complex's master

Done on 2026-12-01 for all 3,020 pages (five readings, 604 each), with `tools/verify_pages.py`. Results per page are
in `verification/<reading>.csv`.

## Method

1. The master bundles (see `PROVENANCE.md`) and the quran-svg archives were downloaded, and each was checked
   against its SHA-256.
2. For each page, the master `.ai` page (a PDF 1.5 document) and the SVG page are drawn at the same scale (the
   SVG's own page transform, 1.3333), and the ink of each is taken (pixels darker than half).
3. The two are lined up by cross-correlation (FFT), with no other change.
4. With a tolerance of 2 pixels (anti-aliasing), two numbers are counted:
   - **official_only**: the part of the master's ink, inside the SVG page's frame, that the SVG does not draw.
     This is what matters: anything of the master's script that is missing or moved.
   - **svg_only**: the part of the SVG's ink that the master does not have. quran-ws redraws the ayah-number
     ornaments, so this is mostly those, and it grows with the number of ayahs on the page.

The running header, the page number and the decorative frame are outside the SVG page's frame and are not
compared; quran-ws leaves them out on purpose.

## Results

| Reading | Pages | Largest official_only | svg_only, median / largest |
|---|---|---|---|
| Hafs | 604 | 0.039% | 2.5% / 11.8% |
| Shu'bah | 604 | 0.030% (603 pages; page 313 below) | 2.2% / 38.6% |
| Warsh | 604 | 0.037% | 2.9% / 13.7% |
| Qalun | 604 | 0.025% | 1.6% / 7.8% |
| Al-Duri | 604 | 0.012% | 2.1% / 10.0% |

On every page, every stroke of the master's script, its marks and its pause signs is drawn by the SVG, at the
same place, within 2 pixels at twice the page's size. The largest svg_only values are on the last pages of the
Mushaf, where short surahs bring many ornaments; the diff images of those pages were looked at, and the extra
ink is the ornaments only.

**Shu'bah, page 313.** Its script sits in a group of its own that quran-ws scaled unevenly: the page is the
master's drawing made 3.1% wider than tall (scales 1.382 across and 1.340 down, against 1.3333 both ways
elsewhere). Measured at those scales, official_only is 0.53% and every word, mark and pause sign is in place;
what is left over is inside the ayah-number ornaments, whose digits move with the stretch. The text is the
master's; the page looks very slightly wider than the printed one.

## What this does not check

- The ayah polygons in `json/` (where an ayah's region is). The Mushafi app checks those separately: each
  ornament matches one ayah region, and each ayah lies on one page.
- The digits inside the redrawn ornaments, beyond lying where the master's digits lie.
