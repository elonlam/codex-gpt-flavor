---
name: visual-explainer
description: "Proactively create a compact inline visual explanation in Codex: a simple SVG/CSS schematic or object/UI mockup, optionally paired with at most one real reference image. Apply it on your own judgment for teaching, how-it-works, device or product anatomy, troubleshooting, comparisons, or whenever a picture reduces confusion; skip for ordinary data charts or when a short text answer is already clear."
---

# Visual Explainer

Make the idea obvious at a glance without turning the reply into a poster. Apply this skill proactively whenever it genuinely reduces confusion—do not wait for the user to name the skill or explicitly ask for a diagram. Use the host's built-in `visualize` surface; this skill adds a low-token "Quick Look" recipe: one simple schematic or mockup, plus at most one real reference image when it genuinely helps.

## Choose the lightest visual that works

- **Trigger yourself** when the user must picture structure, position, sequence, or an interface; when a concept is abstract, a procedure has multiple steps, options/factors are being compared, something is being showcased, or the user sounds unsure and a sketch would answer faster than prose.
- Skip when a short answer, table, or code block is clearer; simple facts, pure chat, and pure code need no decorative visual.
- Default: **one** compact schematic or mockup. If a real object, place, or device is central and a reliable relevant image exists, add exactly **one** real reference image. Do not stack multiple photos, variants, or decorative diagrams.
- Before authoring, load the bundled `visualize` skill in full and follow its fragment and response contract. Read its `technical-illustrations.md` for schematics or `mockups.md` for UI mockups when relevant. For data charts and dashboards, use the built-in `visualize` patterns instead of this Quick Look layout.

## Keep token cost small

- Reuse `assets/glass-pane-template.html` instead of rewriting glass, header, pane, caption, and responsive CSS.
- Use inline SVG basic shapes and theme variables; no chart library or large data payload for a simple diagram.
- Keep the generated fragment compact (aim for about 1–3k tokens of markup; a few thousand is fine, avoid multi-panel bloat). Keep the prose outside the visual to 2–5 short points and do not narrate the drawing.
- **Never print base64 in model output.** Leave `__REFERENCE_IMAGE__` in the HTML and let `scripts/embed_image.py` inject the local image bytes.

## Wallpaper-transparent style

- Root: 24px radius, `background: color-mix(in srgb, var(--background) 46%, transparent)`, `backdrop-filter: blur(22px) saturate(1.1)`, subtle shadow. Keep the parent-surface transparency script from the template.
- Use theme tokens (`--foreground`, `--background`, `--viz-series-1/2`, `--yellow`, `--orange`) and `color-mix`; do not hardcode a light/dark palette.
- Stack the panes below about 580px, keep on-screen labels readable (about 11px+), and verify no horizontal overflow at 360px.
- For a single schematic with no photo, keep one pane (`.grid.single`) rather than leaving an empty half.

## One real reference image

1. Search only if the real photo adds meaning. Use `web_search` when available, otherwise `modsearch` / `browser-search`; confirm the image actually matches the object or story.
2. Prefer public-domain, Creative Commons, or clearly attributable sources. If using an article image, credit the author, publication, and URL in the caption and in the reply. Never invent an image or label an illustration as a photo. Respect display restrictions; do not bypass hotlink/download blocks.
3. Save only the single selected image to a temporary file (or reuse a verified local image). Then run:

   `python "$env:USERPROFILE\.codex\skills\visual-explainer\scripts\embed_image.py" <template.html> <image> <out.html>`

   The default placeholder is `__REFERENCE_IMAGE__`; use `--placeholder` if you changed it. Delete temporary files afterward.
4. If no reliable image is available or fetch fails, keep the schematic only; do not substitute several random pictures.

## Response contract

- Save the final fragment in the thread's visualization directory (follow `visualize` rules) and put the standard `visualize{...}` reference on its own line.
- Final prose: one short "what this shows" line and a few bullets at most. Add the source link when a real image is used.
- In casual chat, at most one sticker at the end is fine; do not add stickers inside a technical body or when the reply is serious.