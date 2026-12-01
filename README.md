# MRE Quran Mushaf

The printed Madinah Mushaf of the King Fahd Glorious Quran Printing Complex, in five readings, as vector pages
with ayah regions, served for the Mushafi app (MRECode). Every page has been checked against the Complex's own
master file, and the Complex's source files are kept here unchanged.

| Folder | What |
|---|---|
| `mushafs/<reading>/kfqc/svg/NNN.svg` | Page NNN (001 to 604): the Complex's artwork as vector paths |
| `mushafs/<reading>/kfqc/json/NNN.json` | The ayah regions (polygons) of page NNN |
| `sources/kfgqpc/` | The Complex's developer files: each reading's Unicode text and font, Al-Tafsir Al-Muyassar, Al-Muyassar fi Gharib Al-Quran, Al-Tajweed Al-Muyassar |
| `verification/` | Page-by-page comparison with the Complex's masters |
| `tools/` | The comparison script |

Readings: `hafs` (Hafs from Asim, 1441 AH), `shubah` (Shu'bah from Asim), `warsh` (Warsh from Nafi', 1442 AH),
`qalon` (Qalun from Nafi'), `douri` (Al-Duri from Abu Amr), the last three 1443 AH.

The whole of each reading is also attached to the `v1.1.1` release as `<reading>-kfqc-svg.zip` and
`<reading>-kfqc-json.zip`.

- Where each file comes from, with checksums: `PROVENANCE.md`.
- How the pages were checked, and what was found: `VERIFICATION.md`.
- Rights and terms: `NOTICE.md`. The artwork and the source files are the Complex's, used on its published terms
  for digital use. The vector tracing and ayah regions are the Quran.ws project's (quran-svg, CC BY 4.0).

Never edit a file under `mushafs/` or `sources/`. A changed file breaks its checksum, and the app refuses it.
