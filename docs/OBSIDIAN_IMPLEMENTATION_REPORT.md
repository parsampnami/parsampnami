# NOVO Obsidian · Founder Edition V2

> V2 archive. For the founder portrait, current artwork, visual checks and release policy see the [V3 report](OBSIDIAN_V3_IMPLEMENTATION_REPORT.md) and [approval checklist](PUBLICATION_APPROVAL.md).

**NOVO_OBSIDIAN_CONDITIONALLY_READY_ASSETS_PENDING**

## Scope and Git history

The implementation commit is `ec19918`. The report is committed separately so the implementation hash can be recorded here.

The previous implementation is preserved on `novo/signature` at `14fb227`. Work proceeded on `novo/obsidian-v2` from that clean state. Review the exact implementation and report commits using `git log --oneline novo/signature..novo/obsidian-v2`. No remote publication, change to account settings or repository visibility occurred.

The [new README](../README.md) uses individual approved reference regions for the name and gyroscope, focus plates, NOVO hall and footer. The compact treatment changes the composition of the founder artwork and engineering cards. The dated contribution city and stack were rebuilt independently. [Design decisions and audit](OBSIDIAN_DESIGN_SPEC.md) · [Artwork inventory](ASSET_MANIFEST.md) · [Reference comparison](REFERENCE_FIDELITY_REPORT.md)

## Initial data rendering

The initial snapshot covers **4 January through 29 December 2026** and was refreshed **30 December 2026 UTC**. The signed-out view returned 368 dated cells. The 360 completed days in the chart contain 445 contributions across 114 nonzero dates. The highest day has 15. Consult the current [activity table](../assets/analytics/calendar.md) for subsequent updates.

GitHub's [GraphQL calendar](https://docs.github.com/en/graphql/reference/objects#contributioncalendarday) would require an authenticated request. The renderer reads the public calendar served on the [Overview](https://github.com/parsampnami) without credentials. It validates account, dates, tooltip associations and counts. This public HTML endpoint may change. The display is limited to signed-out aggregates, which may include anonymized activity depending on the user's own settings. The job never reads private repositories or renders project metadata.

The first date is the left corner. Read 24 consecutive dates toward the upper right, then start the next row down and right. Zero values are flat. Height per contribution is the lesser of 4.4 design pixels and 120 divided by the peak. The first snapshot uses 4.4. Six contributions is the blue-glass threshold. Surface lighting changes appearance while the date and elevation stay fixed. The native table handles images-off reading.

## Checks performed

- Public refresh executed successfully. The offline source replay reproduced the calendar. Six unit tests passed, including incomplete HTML, incorrect account, duplicate or invalid material, stale dates, HTTP 403 and 429, empty calendars, deterministic rendering, unsafe link rejection and card ordering.
- Checked image loading, standalone SVG restrictions, image references, animation durations, public inventory, sequential activity dates and README regeneration. Workflow YAML parsed with read-only scope, pinned actions, no stored credentials and no push. Linux hosted execution still needs verification.
- [Visual QA](VISUAL_QA_REPORT.md) covers six viewports, two themes and both motion preferences. [Compatibility probes](ANIMATION_COMPATIBILITY.md) tested GitHub GFM and a public WebP sample. No release candidate was uploaded. [Transfer measurements](PERFORMANCE_REPORT.md) put wide motion at 3.94 MB and the static layout at 1.15 MB.
- The [company site](https://novoteam.ir/), public Overview, repository list and engineering evidence were reachable. LinkedIn matches the profile link and needs manual validation because automated access returned HTTP 999. Inspect GitHub's raw asset caching and actual mobile app after authorization.

The Linux CPython 3.12 binary download passed pip hash enforcement. Running the local suite with the same Pillow 12.2.0 release reproduced both the PNG and ledger byte for byte from the saved calendar response. The Actions runner itself still requires an authorized deployment.

## Outstanding decisions

The owner-provided reference supplies the titanium hero and company scene. Ring motion is a 2D composite. Separate ring layers or original scene files would enable a true multi-axis 3D turn. The personal signature and company mark await final public usage clearance. Exact product assets, approved descriptions and release decisions remain outstanding. The tracked register is empty. The private queue under the ignored owner folder holds separate candidate cards and screenshots. Refer to [art handoff](PRODUCT_PUBLICATION_POLICY.md) and [approval gates](PUBLICATION_APPROVAL.md).

## Local operation and deployment

Use Python with Pillow installed. The [hash lock](../scripts/requirements.txt) targets CPython 3.12 on Linux x86_64. Other local systems need a compatible Pillow with WebP support. Rendering uses CPU only.

```sh
python scripts/profile.py
python -m unittest discover -s tests -v
python scripts/generate_stats.py
python scripts/validate_assets.py
git diff --check
git status --short
```

The [refresh workflow](../.github/workflows/update-profile.yml) runs at 04:23 UTC and on manual dispatch on the matching repository's default branch. Select **Actions → Contribution City → Run workflow**. Download the matching artifact within seven days. Review both files together and apply them under assets/analytics on a review branch. Merge through an approved PR. The displayed calendar advances only when the reviewed pair reaches the default branch. The bot needs contents read only. The checkout and [artifact upload](https://github.com/actions/upload-artifact/releases/tag/v7.0.1) actions use verified release SHAs. No PAT, additional calendar permission or external hosting is required.

A network timeout, rate limit, missing date, malformed tooltip or account mismatch fails the run. The job makes one read attempt and leaves prior repository artwork intact. Retry later with the manual trigger. If the public markup changes, update the parser and tests first. Never fill gaps by synthesizing activity.

Before deployment confirm the destination. The initial matching public repository lookup returned 404. If an existing repository becomes available, review and preserve its README and history. After owner authorization, apply the reviewed Git tree on a new branch based on the destination default branch, review the rendered diff, and merge by PR. Use [GitHub's matching profile setup](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme). Verify actual signed-out Overview rendering and the artifact job after approval. Revert by reviewed PR if needed.
