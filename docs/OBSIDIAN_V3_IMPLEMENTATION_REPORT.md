# NOVO Obsidian V3 · Founder and products

**NOVO_OBSIDIAN_V3_CONDITIONALLY_READY_PRODUCT_ARTWORK_PENDING**

[Profile](../README.md) · [Register](PRODUCT_ASSET_REGISTER.md) · [Persian owner guide](REPLACE_PRODUCT_IMAGES_FA.md) · [Tests and image swap](OBSIDIAN_V3_VISUAL_QA.md) · [Release decisions](PUBLICATION_APPROVAL.md)

## Audit and preservation

The local implementation commit is `420359f`. The following documentation commit records the owner handoff and results.

The clean V2 checkout at `b005c40` on `novo/obsidian-v2` supplied the signed-off cinematic design. The V2 heading and first hero emphasized the sculpture. The V2 release catalog was empty. The old optional-card templates required an editorial record and regeneration, so the new layout gives each of seven cards a permanent pair of image references. [V2 history and refresh runbook](OBSIDIAN_IMPLEMENTATION_REPORT.md) remains available.

Work is local on `novo/obsidian-v3`. Use `git log --oneline novo/obsidian-v2..novo/obsidian-v3` for the exact change set. The production branch, account settings and product repositories have received no changes.

## Founder and brand

The approved portrait at [parsa-founder-portrait.png](../assets/branding/parsa-founder-portrait.png) is an exact copy of the owner's 1122 × 1402 RGB PNG. Both emblem attachments have the same bytes. [novo-official-logo.png](../assets/branding/novo-official-logo.png) preserves the 2048-square RGBA file, brand colors and original transparency. Expected hashes are in [the offline validator](../scripts/validate_assets.py). These masters are only for retention and future exports. README downloads the composed sections.

The wide scene reserves the left for name, title and engineering statement. A fixed portrait plate is scaled uniformly with feathering along the outer background and lower jacket. The animated V2 titanium gyroscope plays in the far background, behind the shoulder. The compact scene separates portrait and identity vertically and puts the NOVO emblem above PMN. Face, typography, expression, hair and glasses have no motion track. No face generation or facial retouching was used.

The company reveal keeps the approved architecture and metallic lettering. A separate light pass crosses the wall and floor. The original emblem is composited at a constant aspect ratio. The full reveal and PMN footer link to the owner-supplied company website. The former web-extracted SVG and small duplicate navigation glyph were retired. The founder photo and emblem were supplied for this project. Release approval is still separate.

| Component | Wide dimensions | Compact dimensions | Playback |
| --- | --- | --- | --- |
| Hero | 1680 × 580 | 780 × 900 | 50 frames, 10 s WebP or JPG |
| Engineering focus | 1024 × 302 | 471 × 542 | V2 motion and JPG |
| NOVO | 1120 × 186 | 556 × 186 | 9 s WebP or JPG |
| Innovations heading | 1680 × 123 | 1000 × 166 | JPG |
| Seven separate products | 2400 × 720 | 1200 × 600 | Static WebP |
| Stack and activity title | 1024 × 126 | 560 × 238 | SVG |
| Contribution City | 2048 × 468 | Same public snapshot | PNG and linked date ledger |
| Signature | 1600 × 130 | 800 × 172 | JPG |

## Stable product contract

The README stores one picture element per product. The HTML image points to `cover.webp`. Its narrow source points to `cover-mobile.webp` through 1011 px. The catalog order, alt labels and plain text use the seven exact names and subtitles supplied in the owner brief. Policy A embeds both lines inside each image. The release-safe text alternative remains available when the artwork fails. The numbered covers are local review placeholders, with no claimed application screenshot, commercial outcome, investment performance, source destination or externally hosted artwork.

Overwriting an image changes that size on reload. No rebuild or generator is involved. Keep the approved name and subtitle in the art. The second file is optional for an ordinary single-layout change. Both final layouts are required to replace the first review set. For an editorial change only, update the [copy source](../assets/products/catalog.json), run `python scripts/profile.py` and review accessible text. Never run this step just to replace a file.

## Measurements and checks

The 14 current covers total 954,086 bytes on disk. The desktop selection is 647,140 bytes and the compact selection 306,946 bytes. The largest card is 105,152 bytes. The seven stable filenames per layout avoid fetching the alternate crop in the tested browser. Measurements below sum selected artwork bytes before cache, proxy or transport effects. They exclude the unreferenced full-quality sources, GitHub page and native text.

| Setting | Wide | Compact |
| --- | ---: | ---: |
| Reduced motion | 1,991,876 B | 1,547,304 B |
| Motion | 4,000,209 B | 2,900,399 B |

The [QA report](OBSIDIAN_V3_VISUAL_QA.md) records 24 local browser configurations, face stability, GitHub compatibility probes, 10 automated tests and both successful real card replacements. Artwork review JPEGs and full screenshots are local. GitHub's production profile, image cache and the hosted scheduled job still require a separately authorized deployment.

## Approval and operation

The [register](PRODUCT_ASSET_REGISTER.md) holds proposed copy and all pending permissions. Final owner art, cleared subtitles, public reuse consent and authorization to publish remain outstanding. The supplied identity assets are incorporated. The original product plates are subject to an explicit release block. Unapproved disclosure would include sharing a public review branch. Keep all review materials offline until cleared. For actual deployment prepare a clean final snapshot and follow the [checklist](PUBLICATION_APPROVAL.md).

Optional checks with Pillow installed can be run at the repository root.

```powershell
python scripts/validate_product_assets.py
python -m unittest discover -s tests -v
python scripts/validate_assets.py
python scripts/validate_product_assets.py --release
```

The last command must currently refuse publication. The artwork checker only reads files. The unchanged contribution job runs ordinary validation with pinned dependencies, read-only contents and a reviewed artifact pair. A failed calendar response keeps the previous city. Automated checks do not prove commercial accuracy or establish usage rights.
