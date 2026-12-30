# Delivery budget

> V2 archive. For the founder portrait, current artwork, visual checks and release policy see the [V3 report](OBSIDIAN_V3_IMPLEMENTATION_REPORT.md) and [approval checklist](PUBLICATION_APPROVAL.md).

Measured from the local files by summing the seven selected art assets per article. The estimates below describe image payloads. Browser caching, proxy compression, GitHub page chrome, Markdown and speculative requests can change network transfer.

| Asset | Wide static bytes | Narrow static bytes | Wide motion choice bytes | Narrow motion choice bytes |
| --- | ---: | ---: | ---: | ---: |
| Hero | 130,311 | 140,055 | 2,273,254 | 2,252,790 |
| Focus | 155,163 | 146,112 | 672,162 | 661,824 |
| NOVO | 89,733 | 51,848 | 545,830 | 385,114 |
| Stack and activity heading | 65,495 | 65,875 | 65,495 | 65,875 |
| City at initial refresh | 680,673 | 680,673 | 680,673 | 680,673 |
| Footer | 22,771 | 20,072 | 22,771 | 20,072 |
| Emblem | 3,407 | 3,407 | 3,407 | 3,407 |
| **Total** | **1,147,553** | **1,108,042** | **4,263,592** | **4,069,755** |

The separate formation study costs 9,587 bytes static or 43,792 bytes animated in documentation. All 20 images together occupy 8,415,868 bytes. Only one layout and one motion setting need to load on first view. Resizing across breakpoints can fetch additional versions.

City is the only poster above 500 KB. The 2× lossless grid protects the narrow edges of 360 individual dates. Compression and footprint change as the skyline changes. One coupled engineering animation keeps the four cards synchronized. Avoid adding more moving sections until launch artwork is measured. Mobile animation saves primarily on the engineering and NOVO areas. The hero keeps its ten-second motion at both widths.
