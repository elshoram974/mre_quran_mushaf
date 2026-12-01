# Notice: sources, rights and terms

## The Quran

The text of the Holy Quran is the Word of Allah. It is not subject to copyright, and it must never be altered,
cut, or misrepresented. Nothing in this repository changes it.

## King Fahd Glorious Quran Printing Complex (KFGQPC)

مجمع الملك فهد لطباعة المصحف الشريف, Madinah, <https://qurancomplex.gov.sa>.

Everything here that is the Complex's work stays the Complex's, with all rights:

- the Mushaf page artwork in `mushafs/*/kfqc/svg/` (Hafs 1441 AH, Warsh 1442 AH, Qalun, Shu'bah and Al-Duri
  1443 AH), from the Complex's digital Mushaf master files;
- the files in `sources/kfgqpc/`, unchanged as the Complex publishes them on its developer page
  <https://qurancomplex.gov.sa/quran-dev/>: the Unicode Uthmanic text and font of each reading, Al-Tafsir
  Al-Muyassar, Al-Muyassar fi Gharib Al-Quran, and Al-Tajweed Al-Muyassar.

The Complex's published terms of use ("حقوق الاستخدام") state that, with the approval of the Minister of Islamic
Affairs, Dawah and Guidance, its digital Mushaf may be used free of charge by individuals, government bodies and
private and national institutions, including in digital publishing, media, and "websites, software, and other
similar intermediates". Printing the Mushaf inside Saudi Arabia, and importing it there for commercial sale,
remain reserved by Royal Decrees 136/8 (1406 AH) and 9/B/46356 (1424 AH).

The fonts carry their own notice: they are the Complex's property and may not be reproduced or modified without
its express written approval. They are kept here unmodified, only as part of the files the Complex publishes.

## Quran.ws (quran-svg)

The vector pages were traced from the Complex's master files, and the ayah polygons and page metadata in
`mushafs/*/kfqc/json/` were made, by the Quran.ws project, <https://github.com/quran-ws/quran-svg> (release
v1.1.1, commit `b4155f07e4aea087d2c458069acff9f7c7e749f6`). Its own contribution is licensed CC BY 4.0, with
attribution waived for use inside a product; it is credited here anyway. The files are copied byte for byte.

## This repository

The verification code in `tools/` is MIT licensed. What this repository adds is the check that every page's
artwork is the Complex's (see `VERIFICATION.md`), and a stable place to serve the files from.
