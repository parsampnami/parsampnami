# Animation compatibility

> V2 archive. For the founder portrait, current artwork, visual checks and release policy see the [V3 report](OBSIDIAN_V3_IMPLEMENTATION_REPORT.md) and [approval checklist](PUBLICATION_APPROVAL.md).

Motion uses animated WebP inside picture. Compact motion is first, then compact JPEG, then wide motion and finally a wide JPEG. The motion sources require `prefers-reduced-motion: no-preference`. A reader can also choose reduced motion in the operating system. All essential lettering exists on the posters. The two open artwork links wrap a complete picture with newlines around it. Preserve this spacing.

| Layer | What was exercised |
| --- | --- |
| [GitHub Markdown API](https://docs.github.com/en/rest/markdown/markdown) | Tested dummy filenames, media conditions, width, alignment, picture and external navigation in GFM mode. All three picture groups and nine source tags survived. A different inline linking pattern separated img and source in an earlier probe. |
| [GitHub public profile](https://github.com/Platane) | Observed real themed-picture elements around sources and the default image. |
| [GitHub image proxy](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls) | Fetched a public animated WebP sample through the URL returned by the Markdown API. Its proxied bytes retained 100 ANMF chunks. |
| Chrome | Local decode, viewport selection, reduced motion, default poster fallback and missing files checked. |
| Owner profile | Exact repository-relative URL rewriting, the target image cache and app-specific playback still need authorized live review. |

GitHub's [documented picture pattern](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) supplies a fallback image. The REST probe used generic markup. No draft assets were sent. If a client discards sources, it receives the still wide art. Plain text, image alternatives and native links cover failed images. An unsupported client may show a small desktop title on a phone.

The ten-second hero moves ring surfaces through a shallow arc, lights the core, modulates the PMN construction drawing, sweeps polished edges and drifts a few points of light. The four engineering subjects share a clock. Signals follow the neural links and cube network, panels separate and LEDs pulse. The brand loop moves light across the existing wordmark and floor. These are rendered 2D passes on approved artwork. No original 3D meshes, interactive controls, live script, custom page CSS or external animation endpoint are required. The personal mark has a separate study in the design spec. The city stays still between refreshes.
