# Obsidian V3 visual and technical QA

## Render setup

Local Chrome 159 rendered the profile article using the signed-out GitHub Overview layout and cached GitHub typography, sidebar, padding and image constraints. Browser requests to external hosts were disabled during screenshots. The test read README.md and resolved relative files on disk. No profile draft, portrait or product file was uploaded. Live profile behavior, mobile app rewrites and the exact GitHub cache remain publication checks.

| Viewport | Article width | Artwork | Checks in GitHub Light and Dark |
| --- | ---: | --- | --- |
| 1920 × 1080 | 846 | Wide | Passed both motion choices |
| 1440 × 900 | 846 | Wide | Passed both motion choices |
| 1280 × 800 | 846 | Wide | Passed both motion choices |
| 768 × 1024 | 398 | Compact | Passed both motion choices |
| 390 × 844 | 324 | Compact | Passed both motion choices |
| 320 × 640 | 254 | Compact | Passed both motion choices |

All 24 combinations selected the expected art. Each of the 14 visible article images decoded. Each card used the product folder in its catalog position and the correct desktop or mobile source. No article exceeded its available width. Adjacent image boundaries measured within 1.05 CSS pixels. A short heading initially left a visible seam at 320. Increasing the height of the narrow heading resolved that case.

## Visual review and identity

Compared the full page, static banners, motion samples and compact article. Wide keeps the face prominent between identity copy and gyroscope. Compact places the portrait and subtle sculpture above a new typographic lockup. The approved glasses, hair, lighting and black clothing remain visible. At 320 px secondary copy and the calendar grid are small. The name, founder role and card titles remain legible. The native disclosure and linked ledger provide scalable text.

The 1122 × 1402 original portrait and 2048 × 2048 emblem passed SHA-256 comparison to the attachments. Both supplied logo files were identical. The PNG alpha carries the transparent margins. The emblem is scaled isotropically onto the hero, NOVO stage and signature. The initial gyroscope crop obscured part of the near arc. A wider source region and a shoulder-aware blend put the assembly behind the founder. The title, face, PMN and corporate glyph stay fixed. Comparing all 50 decoded hero frames returned one unique face crop per layout, including the glasses and eyes. The test rectangles were (968,50)–(1186,352) wide and (215,45)–(464,369) compact. Both hero loops ran for 10 seconds.

## Fallback behavior

Reduced motion selected JPEG posters. With motion enabled, Chrome decoded the hero, engineering and NOVO WebPs. All 14 card exports are static, including the seven mobile assets. Removing source tags selected the wide static fallbacks. Forcing missing images retained alt text, native contact links, plain text identity, and all seven plain text names and subtitles. An invalid selected file can still show broken-image UI. The source selection mechanism cannot repair a missing file. Validate the pair before release and restore a damaged path immediately.

GitHub's [Markdown API](https://docs.github.com/en/rest/markdown/markdown) preserved the compact WebP source, full-width WebP default, middle alignment and alt in a synthetic GFM sample. A [public static sample](https://www.gstatic.com/webp/gallery/1.webp) fetched through the Markdown renderer's GitHub proxy URL returned HTTP 200, image/webp, RIFF/WEBP and zero animation chunks. See [V2 compatibility probes](ANIMATION_COMPATIBILITY.md) for the animated proxy check. Playback of these specific local assets on the live Overview remains untested.

## Mandatory independent replacement evidence

In this branch's working tree, Chrome reloaded the rendered article at the same paths after a temporary valid substitute was written in place. Each run used the reduced-motion setting so unrelated animation could not affect pixel comparison. The replacement and restore steps used byte copies. The original files were restored in a finally block.

| Slot 03 | Desktop | Mobile |
| --- | --- | --- |
| Test viewport | 1440 × 900 | 390 × 900 |
| Article raster | 846 × 2967 | 324 × 2405 |
| Card top and height | 1252, 254 | 1233, 162 |
| Changed pixel rectangle, right and bottom exclusive | (0, 1252) to (846, 1505) | (4, 1245) to (324, 1394) |
| Files changed besides this one WebP | 0 | 0 |
| README, script, catalog or settings edits for swap | 0 | 0 |
| Original file SHA-256 after restoration | Match | Match |
| Full article pixel difference after restoration | Empty | Empty |

The test image added a visible QA marker to the third card. The changed-pixel rectangles stayed entirely within its bounds. The two other-size counterparts remained untouched in their respective tests. The replacement images, evidence JSON, before, during and restored PNGs and comparison strips remain in the ignored owner review directory.

## File and security checks

- 10 unit tests passed on Pillow 12.2.0. Tests cover image-only replacement, broken containers, dimensions, format, size, missing paths, ordering, approval rejection and links, plus four existing contribution tests.
- The full offline audit passed 37 images and the 360-row date ledger. It distinguishes static covers from the motion WebPs and verifies responsive sources and fallback references.
- The ordinary product check recognizes 14 review plates. The release check rejects them and the outstanding owner approvals. Tests also reject extra destination fields, traversal and duplicate IDs.
- The pinned workflow YAML and permission checks passed. City data, renderer, stack, engineering scenes, workflow and tests for the city are identical to the V2 base. Hosted execution remains unverified.
- Product statements come from the supplied brief. [NOVO](https://novoteam.ir/) and its [portfolio](https://novoteam.ir/portfolio) were reachable and did not verify all proposed descriptions. No product URL was added. The professional link requires a human browser check before release.
