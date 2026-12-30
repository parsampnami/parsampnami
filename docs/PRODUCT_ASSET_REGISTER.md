# Product asset register

**Local owner review only.** All seven slots are present. All 14 current covers are typography-only review artwork. No product has publication permission. The [catalog](../assets/products/catalog.json) records the exact proposed titles and subtitles from the founder brief. The public NOVO site and its portfolio did not independently verify them. Confirm every line with the owner before any release.

| Product | ID | Desktop | Mobile | Required pixels, desktop and mobile | Artwork | Owner decision | Approved public URL | Animation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NOVO KnowledgeOPS | knowledgeops | assets/products/knowledgeops/cover.webp | assets/products/knowledgeops/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| Neovo Flow | neovo-flow | assets/products/neovo-flow/cover.webp | assets/products/neovo-flow/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| NOVO TrustCargo | trustcargo | assets/products/trustcargo/cover.webp | assets/products/trustcargo/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| NOVO Orbit | orbit | assets/products/orbit/cover.webp | assets/products/orbit/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| NOVO NATI | nati | assets/products/nati/cover.webp | assets/products/nati/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| NOVO LMS | lms | assets/products/lms/cover.webp | assets/products/lms/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |
| NOVOSHO | novosho | assets/products/novosho/cover.webp | assets/products/novosho/cover-mobile.webp | 2400 × 720, 1200 × 600 | PLACEHOLDER | AWAITING_APPROVED_ARTWORK | None | Static WebP tested, animation pending |

## How to read the table

- `PLACEHOLDER` means a numbered typography plate. No interface or product results are depicted.
- `AWAITING_APPROVED_ARTWORK` means production art or approval is outstanding.
- `ARTWORK_READY` means final exports have passed file and visual review.
- `OWNER_APPROVED` records explicit consent to the name, subtitle, rights and both crops.
- `PUBLICATION_READY` applies only after the final approval checklist. Preserve `OWNER_APPROVED` in the decision column when the art column advances to this state.

The final column describes the product slot. Static WebP passed the local renderer and a proxy sample. Animation requires separate performance, fallback and reduced-motion review. Only stills enter via the ordinary replacement route. No link is rendered for a product. External destinations would need separate authorization. The fifth item describes research and implies no performance result.

## Replacement and release are separate

The image files are the only inputs needed to change what an existing card displays. The register records editorial decisions and is never read to render a card. Copy changes require a separate accessibility review because alt text and the plain-text profile must still match. Read the [Persian owner guide](REPLACE_PRODUCT_IMAGES_FA.md) for normal replacement.

Run `python scripts/validate_product_assets.py` for local checks. The independent `--release` mode detects original placeholder bytes with the [review fingerprints](../scripts/review_covers.txt) and checks the seven editorial rows. It cannot infer art rights, detect every derivative or confer owner consent. Never overwrite the baseline list with release artwork.
