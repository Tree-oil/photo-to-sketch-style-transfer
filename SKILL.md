---
name: photo-to-sketch-style-transfer
description: "Transform an existing photo into a restrained pencil-and-print illustration while preserving the source composition, subject structure, and visual landmarks, then optionally stack the original and styled image at a requested output ratio (default 3:4). Use for photo-to-sketch, editorial travel-poster, minimal hand-drawn style transfer, or before/after image layouts; do not use for deterministic Canvas/SVG drawings or unconstrained new scenes."
---

# Photo To Sketch Style Transfer

Use the built-in `image_gen` edit workflow by default. Treat the user's photo as the edit target and any separately supplied artwork as a style reference. Do not use the Canvas engine to approximate a photographic scene: this skill produces a raster image, then optionally prepares it for a page or other project.

## Core contract

Preserve the source image's structure before applying style:

- Keep the same broad aspect ratio, camera viewpoint, horizon, subject placement, and depth ordering.
- Retain recognizable landmarks and the path of important lines (for example, a mountain ridge, tree line, river, road, or building silhouette).
- Change the rendering language only: simplify detail into pencil contours, sparse hatching, limited ink-like color blocks, and paper texture.
- Never copy text, logos, watermarks, or interface elements from a reference image unless the user explicitly asks for exact text.

The desired default look is an understated travel-print illustration: warm off-white paper, graphite or blue-gray linework, muted olive/green and dusty blue accents, generous negative space, imperfect but controlled edges, and no glossy digital effects. Keep the palette limited and let the source's natural color relationships guide which landmarks receive color.

## Workflow

1. Identify image roles before generating. Label each input as `edit target` (the photo whose structure must survive) or `style reference` (the artwork whose medium, palette, texture, and layout language should be learned). If only one image is supplied, use it as the edit target and describe the intended style in words.
2. Inspect the edit target with the native visual tools. Summarize its composition in concrete terms before writing the prompt: aspect ratio, horizon location, foreground/middle/background, major silhouettes, and one or two lines that must remain recognizable.
3. Build an edit prompt using the template in [references/prompt-template.md](references/prompt-template.md). Repeat the structural invariants in both the main request and the constraints. Ask for style transfer, not a new subject or a different camera angle.
4. Call built-in `image_gen` in edit mode. Do not switch to the CLI/API fallback unless the user explicitly chooses it and provides the required API setup.
5. Inspect the result for four things: composition fidelity, landmark fidelity, medium/style fidelity, and unwanted text or artifacts. If one category fails, make one targeted follow-up edit that names only that failure and repeats the invariants.
6. Unless the user requests the styled image alone, compose the original on top and the styled result below. Use the user's requested final aspect ratio, or `3:4` by default, following [Output composition](#output-composition).
7. Save the selected raster output non-destructively. If it is for a project, move/copy it into the project and report the exact path. Do not overwrite an existing asset without explicit permission.

## Output composition

Interpret a ratio such as `3:4` as final canvas width:height, not the ratio of either individual panel. The default output is `1536x2048` (`3:4`). Honor any positive `W:H` ratio the user specifies; choose an appropriate pixel size that preserves that ratio when they do not specify dimensions.

The final image is one continuous canvas containing two visual regions in this order:

1. original photograph on top
2. generated pencil-print image on the bottom

Join the regions directly with no gutter, divider line, border, or card treatment. A natural change from the photo to the styled image's warm paper background is expected; do not add a blur or gradient across the artwork merely to hide that transition.

Use `scripts/compose_before_after.py` after style generation. Its default `contain` mode preserves the complete source and may add warm off-white letterboxing. Use `--fit cover` only when the user explicitly prefers edge-to-edge output and the crop does not remove an essential subject. Do not stretch either image. The optional `--gap` argument exists only for users who explicitly request spacing; its default is `0`.

```bash
python3 scripts/compose_before_after.py \
  --original path/to/original.png \
  --styled path/to/styled.png \
  --output path/to/final.png

# Custom final ratio and width
python3 scripts/compose_before_after.py \
  --original path/to/original.png \
  --styled path/to/styled.png \
  --output path/to/final.png \
  --ratio 1:1 --width 2048
```

The script requires Pillow. If it is unavailable, report the dependency rather than replacing the composition with an unverified manual conversion.

## Prompt decisions

Use the user's requested style as the source of truth. The reference example in this skill suggests pencil/print travel art, but it is not a requirement when the user asks for another medium. Keep augmentation narrow: add only details that make structure retention or the requested medium clearer.

Useful phrasing:

- “preserve the original composition and recognizable silhouettes”
- “translate photographic detail into selective graphite contours, dry-brush grain, and sparse cross-hatching”
- “limited muted palette on warm uncoated paper”
- “quiet editorial travel print, generous negative space, handmade registration”

Avoid:

- photorealism, glossy gradients, 3D rendering, neon saturation
- rearranging or inventing landmarks
- adding people, text, logos, borders, captions, or watermarks
- turning the image into a generic landscape that no longer matches the input

For detailed prompt structure and worked examples, read [references/prompt-template.md](references/prompt-template.md). The image model makes the style decision; the composition script only places the original and styled bitmaps into a deterministic final layout.
