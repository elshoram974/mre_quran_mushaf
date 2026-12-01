# Provenance

Where every file in this repository comes from, with its checksum. Checked 2026-12-01.

## Official download hosts

The Complex's hosts, `download.qurancomplex.gov.sa` and `dm.qurancomplex.gov.sa`, answer with an HTML page (or
not at all) from outside Saudi Arabia, and four of the five master bundles have since been taken off
`dm.qurancomplex.gov.sa`. The copies used here come from the byte-identical mirror at `cdn.quran.ws/KFGQPC/`
(index: <https://github.com/quran-ws/kfgqpc-resources>). For the developer files, the Complex publishes an md5
and a sha1 on each download page; five of the seven copies here match them, and the other two are explained under
their table. From inside Saudi Arabia, the official links below can be
downloaded and compared with these checksums.

## Mushaf master files (not stored here, only checked against)

Adobe Illustrator bundles (each page a PDF 1.5 document), 604 pages per reading. Every page in `mushafs/` was
compared with its master page (see `VERIFICATION.md`).

| Reading | Official link | Bytes | SHA-256 |
|---|---|---|---|
| Hafs, 1441 AH | <https://dm.qurancomplex.gov.sa/Download/1441-AI-hafs.zip> | 466,430,736 | `280c5d71ca16aaeeb3a343be1b92c76fa6df71d0671e202c026fde12402d9eef` |
| Warsh, 1442 AH | <https://dm.qurancomplex.gov.sa/Download/1442-ai-warsh.zip> | 417,437,136 | `2a0c65131dac5a922502fb4740034fb4ffc57792a0b6e5c1cc34c5a3339dd5d7` |
| Qalun, 1443 AH | <https://dm.qurancomplex.gov.sa/Download/1443-qalon.zip> | 551,792,593 | `08ebd0b0ecbc5822da1eaa13a77e93a920383ee652a3b72bec09ec59de35f2da` |
| Shu'bah, 1443 AH | <https://dm.qurancomplex.gov.sa/Download/1443-shubah.zip> | 543,538,523 | `a788777b56a1784ab8aecd042fc0149e4e96a019450a24f586a4552d0d2dd426` |
| Al-Duri, 1443 AH | <https://dm.qurancomplex.gov.sa/Download/Douri-1443.zip> | 482,791,633 | `f43a49555fd8c63774725e670a16c002a6024e40ad5601c8adc72846ca581c85` |

## `mushafs/`: vector pages and ayah polygons

From the quran-svg release v1.1.1 (<https://github.com/quran-ws/quran-svg>, commit
`b4155f07e4aea087d2c458069acff9f7c7e749f6`), only the 604 numbered pages of each reading (the per-surah crops
in the archives are left out). Each file is byte for byte as in these archives, which are also attached to this
repository's releases:

| Archive | SHA-256 |
|---|---|
| `hafs-kfqc-svg.zip` | `5d5e29eae66d9353dd8e0e51af4274c7768f81f722414b538dfd7c8de014fc91` |
| `hafs-kfqc-json.zip` | `27dd192cec6b5f919ffd6e7df5216464aa57a671e326fc1a37a9d82dee3f6c13` |
| `shubah-kfqc-svg.zip` | `1b37e01d3b3e605aec3c253ec3122970255ed5c05c3e9f6158811e63378e37ed` |
| `shubah-kfqc-json.zip` | `5e9d8f1a4e261261ca7c192511dcd3f99df2352d30aaa0818935faf6e8c68651` |
| `warsh-kfqc-svg.zip` | `bee1286ad1993e7c9feb835c2ab3018454bcb5915c48ec19f6073f70921280f2` |
| `warsh-kfqc-json.zip` | `7afc9145135a2571d225bc4c70c949f8e6266a48405ba6cafbc083ffcb300ff4` |
| `qalon-kfqc-svg.zip` | `4f6b42a9247048addeeca498bf69c789a730dc503fc372324b1114f03e0d7b3b` |
| `qalon-kfqc-json.zip` | `c175a217a96c0a0ee3a2a722fd43ecef7a50e89b4b5b452f3cb234240c838796` |
| `douri-kfqc-svg.zip` | `1460746a114a4f797a67ad8aa34e95680b0b025e1c5bad0113a100396764c945` |
| `douri-kfqc-json.zip` | `76ad9de9636dfe6225a4d05240e1a4235e2f41cfbedce1ffee427ffd69e19008` |

The SHA-256 of every single page file is in the manifests of the Mushafi app
(`assets/quran/svg/<edition>_manifest.json`), and all 6,040 files here match them.

## `sources/kfgqpc/`: the Complex's developer files

Unchanged, from <https://qurancomplex.gov.sa/quran-dev/>.

| File | Official link | md5 of the file | SHA-256 |
|---|---|---|---|
| `UthmanicWarsh_v2-1.zip` | <https://download.qurancomplex.gov.sa/resources_dev/UthmanicWarsh_v2-1.zip> | `4701e8bbf053098220cf2cf4cda206a1` | `d847a7e7002dfbed5d28db6684fd1d9c3d50b8bb63ad64cb38a46b9dad788b47` |
| `UthmanicQaloun_v2-1.zip` | <https://download.qurancomplex.gov.sa/resources_dev/UthmanicQaloun_v2-1.zip> | `964208ff04c8aadd3ddc1be262d8cfd3` | `6988b782b4268c70a11bc807223fcf2b131a9879a48aad34eb65af523fcb144d` |
| `UthmanicDouri_v2-0.zip` | <https://download.qurancomplex.gov.sa/resources_dev/UthmanicDouri_v2-0.zip> | `a60bdd18397b3e27e4617478968a35c8` | `84e5569790f96b05896b8f44ebe8d82d98377a929ac0e87dd8af4dbec52cb0c1` |
| `UthmanicShuba_v2-0.zip` | <https://download.qurancomplex.gov.sa/resources_dev/UthmanicShuba_v2-0.zip> | `5cda29121bf0d7234e039002e1fbf600` | `977e64f3f889c084dc82aec4e97092836ca61777cdc93c3ee7da6f59592efbcf` |
| `hafs_tafseerMouaser_v3.zip` (Hafs text and font, Al-Tafsir Al-Muyassar) | <https://download.qurancomplex.gov.sa/resources_dev/hafs_tafseerMouaser_v3.zip> | `b38703983d438a5cd22269b746eaac0c` | `443a6927dbbf9df0fb63792dc83b83511f7d308f3ec322c9230fbebfe3c69c86` |
| `MuyassarGhareeb.docx` (Al-Muyassar fi Gharib Al-Quran) | <https://download.qurancomplex.gov.sa/resources_dev/MuyassarGhareeb.docx> | `ffd3c58f51f8a69340a205b71bf1e870` | `8a7af5decb94ee465b77c0eded05e018c6bf813fc544455bd0faebfcc84a8cb2` |
| `Tajweed_Muyassar.docx` (Al-Tajweed Al-Muyassar) | <https://download.qurancomplex.gov.sa/resources_dev/Tajweed_Muyassar.docx> | `b4a265a810c0ce4a722019791910b67e` | `f61272c718568295264d41130bde128a53adad2a189ae1c1fcb9a5f76e7fe63f` |

The md5 the Complex shows on its page matches the file for the four readings and Al-Tajweed Al-Muyassar. For
`hafs_tafseerMouaser_v3.zip` and `MuyassarGhareeb.docx` the page shows an older md5
(`5601682965e32f4dd6992c7600fdccc3` and `7e22381eedb152ee7ed6488f2395c6cd`): the served files were replaced after
the page was written (`hafs_tafseerMouaser_v3.zip` was last changed on the server on 2024-11-26). The Tafsir zip
was also downloaded directly from the Complex's site by the Mushafi project owner, and that copy has the same
SHA-256 as the one here.
