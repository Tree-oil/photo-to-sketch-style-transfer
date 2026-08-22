# ImageGen Edit Prompt Guide

Use this guide only when preparing the Codex built-in `image_gen` edit. Replace bracketed fields with observations from the actual target; omit irrelevant lines rather than sending placeholders.

## Base prompt

```text
Use case: structure-faithful photo style transfer
Standalone artwork layout: [poster vignette / full-frame illustration]

Input roles:
- Image 1, edit target: the source photograph whose scene geometry and landmarks must survive.
- Image 2, style reference (if present): borrow only its simplification, graphite/print line quality, muted spot palette, paper texture, and layout restraint. Do not copy its subject matter, text, logo, or watermark.

Primary request: Transform the edit target into a minimalist pencil-and-vintage-print illustration. This is the same scene translated into a different rendering language, not a redesigned or replacement scene.

Structural invariants: [aspect ratio or final canvas intent]; [viewpoint and horizon]; [foreground]; [middle ground]; [background]; [signature silhouettes]; [important road/river/roof/body lines]. Preserve their placement, proportions, depth order, and perspective.

Visual compression: Group distracting photographic noise into a clear hierarchy of readable shapes, but retain expressive pencil texture that describes materials, depth, foliage, hair, fur, fabric, or atmosphere. Keep natural variation in line density. Do not flatten every surface into uniform blocks. The image must remain legible when viewed small.

Medium: restrained graphite contours, selective-to-moderate cross-hatching, dry-brush or screen-printed grain, slightly uneven hand-printed edges and registration, matte warm uncoated paper. Use two to four desaturated spot colors plus the paper tone; favor charcoal, blue-gray, and muted olive when appropriate to the source.

Layout: [layout-specific instruction below]. Return only the standalone styled artwork from this generation call; the before/after comparison will be composed separately from this output.

Constraints: Preserve the target's recognizable scene and signature lines; change rendering style and detail density only. No new landmarks, people, objects, or changed camera angle. No text, letters, logo, watermark, caption, frame, or border unless explicitly requested.

Avoid: indiscriminate tracing of every pixel, completely flat posterized surfaces, watercolor washes, digital oil painting, cartoon outlines, photographic filtering, smooth glossy gradients, neon saturation, 3D rendering, and a generic substitute scene.
```

## Layout-specific line

Choose one:

- **Poster vignette:** `Render the complete source scene as a compact centered vignette on a larger warm off-white paper canvas, leaving roughly 45–70% calm negative space around it. Preserve the scene's internal geometry and recognizable silhouettes while shrinking only its footprint on the paper. No typography.`
- **Full-frame illustration:** `Fill the frame with the illustration and closely preserve the source crop, aspect ratio, horizon position, and edge relationships. Do not add large outer margins.`

## Concrete observation example

For a mountain valley target:

```text
Wide landscape viewed from meadow level; connected snow ridge across the upper middle; dark conifer band separates the peaks from the open field; pale road enters low in the foreground and curves toward center-right; low barriers and a pale streambed occupy the right foreground. Keep the exact ridge rhythm, forest-band height, meadow proportions, and road curve. Merge individual trees, grass blades, snow texture, and small rocks into simplified printed masses.
```

Concrete spatial observations are more useful than “keep it similar.” For portraits, preserve pose, body proportions, clothing silhouette, occlusion, and object interactions. For architecture, preserve axes, tier counts, rooflines, openings, and perspective.

## One-pass handling

Submit this prompt once. The first successfully returned image is the final standalone artwork. Do not perform a second aesthetic validation, follow-up edit, alternative generation, or self-directed simplification pass. In particular, do not treat moderately rich graphite linework, hatching, grass texture, hair detail, fur detail, or material grain as a reason to regenerate.

Retry only after a technical failure that produces no usable image, and reuse the same prompt. A later explicit user request for revision permits a new edit pass.
