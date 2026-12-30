# Publication controls for showcase cards

**Historical V2 policy.** The V3 seven-slot [register](PRODUCT_ASSET_REGISTER.md), [Persian replacement instructions](REPLACE_PRODUCT_IMAGES_FA.md) and [approval checklist](PUBLICATION_APPROVAL.md) supersede the following V2 workflow. Never publish private Git destinations, internal screenshots, customer information, source, unpublished results or draft URLs.

The V2 release register was empty. Empty releases omitted the heading and all cards. The offline preview and its editorial register were confined to the ignored owner folder.

## Artwork handoff

For each approved card provide the display name, approved one-line value proposition, public artwork usage rights, order and optional public destination. Leave a destination empty when there is no verified public landing page. Product names, rights and artwork must all be approved before files enter a public Git tree.

| Delivery | Composition | Title safe area | Subject safe area |
| --- | --- | --- | --- |
| Wide master 2048 × 240 | Export 1024 × 120 | x=132–730, y=54–186 | x=820–1880, y=26–214 |
| Compact master 1120 × 292 | Export 560 × 146 | x=42–622, y=50–224 | x=672–1068, y=38–254 |

Use sRGB, no metadata, an 8% soft transition at the title boundary and an inset 1 px gray-blue frame at export size. Keep the name fixed. A motion pass may use an 8–10 second loop in WebP, with a matching standalone JPEG. Keep video, source composites, underlying captures and unpublished drafts outside the repository. Provide a clean still even when animation is approved.

## Adding, removing and reordering

1. After approval, supply `assets/products/heading/{wide,compact}.jpg` at 1024 × 37 and 444 × 37 when adding the first card. Supply each card under `assets/products/<id>/` as `wide.jpg` and `compact.jpg`, plus both WebPs when requested.
2. In approved.json insert one object per reviewed card. The fields are `id` (lowercase slug), `approved` (true), `name`, `summary`, optional `url` and optional boolean `motion`. Public links currently accept only HTTPS on the owner domain without query or fragment. Review the allowlist if the owner approves another destination.
3. Reorder the list to change display order. Remove withdrawn entries and their exported files, including the heading after the last removal. An exclusion from a later revision cannot retract public history.
4. Run `python scripts/profile.py`, `python scripts/validate_assets.py` and the tests. Check mobile, both themes, motion and every destination. Review staged paths and obtain publication approval separately.

Only add approved material to the tracked folder. The validator rejects unused artwork. The register records editorial approval, which requires human review of the actual files and copy.
