# Prompt Template

Use this as a compact scaffold for a built-in `image_gen` edit call. Keep the input roles explicit and replace bracketed fields with observations from the actual images.

```text
Use case: style-transfer
Asset type: [travel print / editorial illustration / website image / other]
Input images:
- Image 1, edit target: the original photograph. Its composition and landmarks must remain recognizable.
- Image 2, style reference: the supplied artwork. Borrow its medium, palette, paper, line quality, and restraint only.

Primary request: Transform Image 1 into a minimal pencil-and-print illustration inspired by Image 2.
Source structure to preserve: [aspect ratio]; [horizon or major division]; [foreground]; [middle ground]; [background]; [important lines or silhouettes].
Style/medium: graphite contour drawing, selective dry-brush fill, sparse cross-hatching, slightly uneven hand-printed edges, warm uncoated paper.
Color palette: off-white paper with a limited muted palette derived from the source; blue-gray for distant forms, olive/green for vegetation, charcoal for contours.
Composition/framing: same viewpoint, crop, horizon, depth ordering, and landmark placement as Image 1; generous calm negative space where it already exists.
Constraints: change rendering style only; preserve the recognizable mountain/forest/field/road (or the actual landmarks observed); no new objects; no text; no logo; no watermark; no border; no glossy effects.
Avoid: photorealistic detail, neon color, 3D shading, generic replacement landscape, altered camera angle, rearranged silhouettes.
```

## Worked landscape observation

For a wide mountain-valley photo, an observation may read: “wide landscape crop; horizon around the upper-middle; snow peaks form a connected rear ridge; dark conifer band separates peaks from the open meadow; a pale road enters from the lower foreground and curves toward the center-right; stream and low barriers sit near the right foreground.” Put observations like these in `Source structure to preserve`; they are more useful than vague requests such as “keep it similar.”

## Architecture and portrait observations

- Symmetrical landmark architecture: “portrait crop; exact central axis; stacked circular roofs expand toward the bottom; finial centered at the top; repeated eaves and central stair remain aligned; preserve tier count and silhouette.”
- Street portrait: “portrait crop; one person centered slightly left; compact camera held directly in front of the face; bent arm and hand-camera relationship unchanged; dark sleeveless top and shoulder bag; brick entrance and diagonal metal railings retain their perspective.”

For people, preserve pose, body proportions, clothing silhouette, and object interactions. Do not claim exact identity preservation when the face is substantially hidden; instead preserve all visible identity cues and the occlusion itself.

## Targeted iteration prompts

If the first result drifts, make one correction at a time:

- Structure drift: “Keep the exact original mountain ridge, forest band, meadow proportions, and curving road path from Image 1. Do not redesign the landscape; change only the rendering back toward the pencil-print style.”
- Style drift: “Keep the current composition unchanged. Reduce realism and convert detail into graphite contours, sparse hatch marks, muted flat ink shapes, and warm paper grain.”
- Palette drift: “Keep composition and linework unchanged. Desaturate to off-white, blue-gray, olive, and charcoal; remove bright cyan, vivid green, and glossy contrast.”
- Artifact drift: “Keep all scene content and style unchanged. Remove every letter, logo, watermark, caption, frame, and invented object.”
