# Prompt compilation

## Build the prompt from approved visual decisions

Start with the intended image and the specific relationship visible in it. Replace an abstract theme with something the model can depict. “A second set of stitch holes continues the road across the tear” gives the model a visual task. “Community resilience” can guide a human handoff but is too broad to place on the page.

```text
Image intent and frame: [art plate or composed visual, target framing]
Subject and action: [concrete object, relationship, and physical evidence]
Placement: [focal position, scale, viewpoint, crop, clear copy regions]
Rendering: [medium, material, light direction, palette roles]
Reference inputs: [each supplied image and its intended role, if applicable]
Constraints: [copy treatment, approved elements, specific distracting features to exclude]
```

Use only the fields that affect the chosen image. Keep exact export dimensions, masks, or aspect-ratio flags in the tool's documented arguments when supported. If the tool cannot match the target dimensions, choose an available frame with room to crop and finish the final canvas in a layout tool. List the target frame and the actual generated size separately when they differ.

## Decide where type belongs

- Request an art plate with explicit quiet regions when the layout needs precise text, functional marks, or editable copy. Hand off the approved strings separately with priority, placement, and wrapping. Leave factual placeholders in the draft until the copy is supplied.
- When text is integral to the art, give the generator only the intended strings, their placement, and their reading order. Preserve accents, case, punctuation, and intentional line breaks in the prompt. Inspect the resulting text. Correct errors in a layout tool or re-render the affected area.
- Use the actual logo and functional QR files in the layout. Describe their reserved regions to the model without asking it to invent replacements.

## Compile an edit

1. State which input is the source image. For a local fix, describe the region and the desired result. Use a mask if the selected tool supports one and it serves the edit.
2. State the important invariants by name. For example, preserve the cutout silhouette, margins, background value, and headline position while reducing texture behind the date line.
3. Compare the returned image with the source. Check both the change and the protected elements. If the tool shifts protected features, use a more localized edit or composite a corrected layer.

See [the cover example](example-workflows.md#the-cracks-between-stops) for an art-plate prompt with a separate typography handoff.
