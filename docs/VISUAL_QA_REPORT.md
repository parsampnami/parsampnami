# Visual QA

> V2 archive. For the founder portrait, current artwork, visual checks and release policy see the [V3 report](OBSIDIAN_V3_IMPLEMENTATION_REPORT.md) and [approval checklist](PUBLICATION_APPROVAL.md).

## Test setup

Chrome rendered the Markdown article on a local copy of the public GitHub Overview layout, using cached GitHub styles, sidebar, content padding and native image constraints. Synthetic GFM tests informed the picture wrapper and media selection. The tested article uses no CSS or scripting of its own. Chrome automation and local layout files remain outside the public tree.

| Viewport | Available article | Layout | Results |
| --- | ---: | --- | --- |
| 1920 × 1080 | 846 | Wide | Light and dark, poster and motion passed |
| 1440 × 900 | 846 | Wide | Light and dark, poster and motion passed |
| 1280 × 800 | 846 | Wide | Light and dark, poster and motion passed |
| 768 × 1024 | 398 | Compact | Light and dark, poster and motion passed |
| 390 × 844 | 324 | Compact | Light and dark, poster and motion passed |
| 320 × 640 | 254 | Compact | Light and dark, poster and motion passed |

## Inspection

All cases passed horizontal overflow checks. Chrome decoded all seven images, loaded three animated selections per normal motion setting, and selected posters for reduced motion. Removing all sources loaded the wide default. Forced failures retained image alternatives, the expandable native profile, contact links and the activity table. The animation decoder checked each WebP frame, dimensions, looping flag and duration.

Previously the light theme showed 5–11 px white stripes. Middle alignment on full-width images and combining two adjacent short titles into one asset brought final measured boundaries within one pixel. Inspected both compact and full-width compositions, private cards, reflections, contrast and skyline against the supplied reference. The smallest screenshot makes the hero tagline, website and graph detail secondary. Use the plain text disclosure and the linked daily table at small sizes.

The local preview directory contains six article crops per theme, desktop and phone motion frames, two private candidate previews and two comparison sheets. Keep the candidate previews and comparisons offline. Inspect the live target after deployment using [compatibility notes](ANIMATION_COMPATIBILITY.md).

Review of decoded motion frames revealed that the backend panel sampled coordinates from the full reference inside the shorter engineering canvas. Corrected its vertical origin, rendered both loops again and compared the first, quarter, midpoint and last frames. The release checker also compares motion and poster luminance for all four subjects. Full engineering plates increased the measured animation budget.

## Repeat checks

1. Set the profile layout and OS preference before opening the Overview. Check 1920, 1440, 1280, 768, 390 and 320 px at 100% browser zoom.
2. Confirm one hero, four cards, a clickable wordmark, the reviewed product order when present, legible stack, dated activity link and working contact links.
3. Switch light and dark themes. Verify black gutters, crisp type, correct cell heights, artwork edges and no horizontal scrolling.
4. Enable reduced motion. Reload and verify JPGs for the first three sections. Disable images and expand the text profile. Inspect GitHub's rewritten sources and ensure no remote widget is required.
