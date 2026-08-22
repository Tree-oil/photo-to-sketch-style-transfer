---
name: tree-photo-to-sketch-style-transfer
description: "Transform an existing photo in one built-in ImageGen pass into structure-faithful pencil-and-print art, then deliver both the first successful artwork and a softly blended original-to-art comparison by default. Use in Codex for photo-to-sketch, restrained editorial/travel-print style transfer, or before/after presentation; do not use for deterministic Canvas/SVG drawing or unconstrained scene generation."
---

# Tree Photo To Sketch Style Transfer

Use Codex built-in `image_gen` in edit mode. The result is a raster style transfer, not a Canvas/SVG reconstruction and not a generic scene inspired by the source.

## Desired transformation

Preserve the source scene's visual identity while reducing its information density:

- Keep the camera viewpoint, perspective, horizon, depth order, subject proportions, landmark silhouettes, and paths of important lines.
- Consolidate photographic detail into a readable hierarchy of layers and shapes. Remove distracting micro-detail, but retain expressive pencil texture that communicates material, depth, foliage, hair, fur, fabric, or atmosphere.
- Render those shapes with restrained graphite contours, selective-to-moderate hatching, dry printed grain, slightly imperfect registration, and two to four muted spot colors on warm off-white uncoated paper.
- Aim for a quiet vintage travel print or editorial printmaking illustration—not a conventional full-detail pencil sketch, watercolor painting, digital filter, or photorealistic repaint.

The characteristic default palette is blue-gray for distant forms, charcoal for structure, muted olive for vegetation, and the paper color as an active light tone. Adapt the hues when the source requires it, but keep the palette limited and desaturated.

## Input roles

Identify each image before generating:

- `edit target`: the user's photo; its structure must survive.
- `style reference`: artwork used only for medium, palette, paper, line quality, simplification, and layout language.

A reference may itself show an original photo and a styled result together. Treat the styled region as the style evidence; do not copy the reference's landscape, text, logo, watermark, or other content into the target. If only the target is supplied, use the default art direction above.

## Default deliverables

Unless the user explicitly requests only one result, deliver two separate files:

1. **Standalone styled artwork:** the direct first ImageGen result, with no source-photo panel, caption, logo, watermark, border, or invented object.
2. **Blended before/after composite:** the original above and the same styled artwork below, joined through a localized soft gradient rather than a hard seam. Produce this deterministically with [Output composition](#output-composition), not with another generative image call.

For the standalone artwork, use the layout implied by the request:

- **Poster vignette:** for the sample's minimalist layout or generous negative space, place the intact scene as a compact centered illustration on a larger warm-paper canvas. Preserve the scene's internal viewpoint and geometry while allowing its footprint on the paper to shrink. Leave roughly 45–70% of the canvas as calm paper when no tighter proportion is requested. Do not add typography unless requested.
- **Full-frame illustration:** when the user wants the artwork to fill the frame, keep the source crop and aspect ratio closely and do not introduce large outer margins.

## Workflow

1. Inspect the edit target with native visual capability. Record its aspect ratio, horizon or major division, foreground/middle/background, dominant silhouettes, and one or two lines that make it recognizable.
2. Read [references/prompt-template.md](references/prompt-template.md) when preparing the generation prompt. Select the standalone artwork layout and state both the structural invariants and the details to simplify.
3. Call Codex built-in `image_gen` exactly once in edit mode with every required target and reference image attached. Do not use an API/CLI fallback unless the user explicitly requests it and supplies the required setup.
4. Treat the first successfully returned image as the final standalone artwork. Save or copy it non-destructively without a second aesthetic review, follow-up edit, alternate generation, or self-directed correction.
5. By default, run the deterministic composition helper with the original and that saved first result to create the second, softly blended comparison file. This does not count as another generation pass. Skip it only when the user requests the standalone result alone.
6. Report both output paths clearly. Do not overwrite existing assets without permission.

## One-pass rule

Do not start a second ImageGen call because the first result seems too detailed, too textured, insufficiently simplified, compositionally imperfect, or aesthetically improvable. Do not announce that the result will be checked and then corrected. Richer pencil line density and material texture are acceptable and often preferable to a flatter second version.

A retry is allowed only when the tool call fails technically or returns no usable image file. A retry should use the same prompt rather than introduce a new art direction. If the user later explicitly asks for a revision, that request authorizes a new edit pass.

Apply these invariants while writing the prompt before generation; they are not a post-generation review loop:

- **Recognition:** preserve the source silhouettes, perspective, subject relationships, and signature lines—not merely the same type of subject.
- **Selective simplification:** group distracting photographic noise while retaining useful pencil detail and varied material texture; do not force every surface into broad flat blocks.
- **Medium:** request visible graphite or dry-print linework, controlled hatching, matte paper grain, imperfect edges, and no glossy digital finish.
- **Palette:** generally use two to four muted inks plus paper; avoid neon color, smooth cinematic gradients, and unnecessary full-color rendering.
- **Layout:** in vignette mode, deliberately create negative space without changing the scene's internal geometry.
- **Cleanliness:** request no accidental caption, letters, logo, watermark, border, duplicated landmark, invented person, or unrelated object.

The deterministic comparison should use a narrow smooth gradient band, with no hard horizontal cut, visible divider, broad blur, or ghosting across unrelated parts of the images.

Do not promise pixel-exact geometry from a generative edit. When identity-critical faces, products, or architecture must be exact, state the limitation and preserve the strongest visible cues.

## Output composition

Use `scripts/compose_before_after.py` for the default second deliverable. A ratio such as `3:4` means the final canvas width:height; the default is `1536x2048`. The original appears on top and the styled image below, with no divider, border, or caption.

The helper creates a smooth vertical crossfade centered on the join. Its default blend band is about 8% of the final canvas height; `--blend` sets an exact pixel height and `--blend 0` requests a hard join. Keep the blend localized: it should soften the transition, not blur or dissolve the main content of either panel.

The default `contain` mode preserves the complete images and may add warm off-white letterboxing. Use `--fit cover` only when the user prefers edge-to-edge output and the crop will not remove an essential subject. Never stretch either image. The legacy `--gap` option remains available for an explicitly requested gap and disables the automatic blend; do not combine a positive gap and positive blend.

```bash
python3 scripts/compose_before_after.py \
  --original path/to/original.png \
  --styled path/to/styled.png \
  --output path/to/before-after.png

# Optional custom final ratio and width
python3 scripts/compose_before_after.py \
  --original path/to/original.png \
  --styled path/to/styled.png \
  --output path/to/before-after.png \
  --ratio 1:1 --width 2048 --blend 192
```

The helper requires Pillow. If it is unavailable, report the dependency instead of improvising an unverified compositor.
