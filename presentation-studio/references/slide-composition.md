# Slide Composition

## Start with the viewer

For a new slide or a substantial redesign, decide what the viewer must notice first, compare second and remember last. Express the takeaway in one sentence. Choose a focal element that actually demonstrates it. Give other elements one function each, such as evidence, explanation, orientation, navigation or atmosphere. Drop a purely ornamental element if it competes with the focal point and its removal is within scope. Preserve required template assets and attribution.

Map roles to real objects. Keep separate records for reading order, stacking order, and animation order. A foreground label may appear last and sit above the evidence. A diagram may be visually central even if a short title is read first. Mark immutable anchors and protected zones around axes, key numbers, faces, credits and relevant chart extrema. Leave an intentional corridor for motion if the slide will animate.

## Choose a composition from the content

| The viewer needs to | Arrange the evidence |
| --- | --- |
| Understand one striking idea | Give the focal image or number the largest uninterrupted field. Offset the supporting copy into quiet space. |
| Compare alternatives | Use a common baseline, scale and matching positions. Preserve enough separation that each label belongs to a single alternative. |
| Follow a sequence | Use a clear path with short links. For a branch, share the starting point and separate the endpoints. |
| Inspect a detail | Keep the overview as an anchor. Mark the source area and place the enlarged detail beside it with an unobstructed connection. |
| Read a chart | Reserve room for units, labels and source lines before scaling the plot. Place the explanation close to the data it explains. |
| Recognize a change across slides | Reuse the same reference frame and object identity. Only the property that explains the change should move prominently. |

For Persian content start the narrative on the right when appropriate. Preserve left-to-right chronological axes and the order of market data. Use separate direction rules for the slide and the plot. Coordinate with persian-slide-layout for text direction and persian-typography for script shaping.

## Place and refine

1. Measure the actual canvas and template anchors. Block out focal area, supporting region and clear space before styling. Use repeated edges and a small family of gaps. Keep within-group gaps smaller than the space between unrelated ideas.
2. Build the visual stack from backdrop to evidence to annotation. Group parts that move or scale together while preserving editability. Attach a leader to the point it describes. Avoid crossings and ambiguity. Keep text off faces, busy textures and chart marks.
3. Check optical weight. A dark or saturated object can dominate a larger pale one. Use negative space, crop, contrast or scale to redirect attention. Avoid automatically centering every object or forcing every slide into equal boxes.
4. Compare adjacent slides at thumbnail size. Preserve orientation during a comparison. Change the composition when the teaching task changes. Keep existing content intact for a layout-only edit.

## Test the composition

For a PPTX, use [the layout check](check.md) on the actual saved version, especially for dense or animated content. It reports positions, alignment drift, insufficient gaps, unintended overlap, reading-order conflicts and reversed overlays for named objects. Use its shape IDs and bounds to prepare the movement plan in powerpoint-morph-motion. Check the pre-click, intermediate and final states.

Render the slide when possible. At thumbnail size, name the first element that catches your eye. Compare it with the intended focus. At presentation size, trace each label to one referent, check actual text extents and inspect the densest region. Fix unintended problems and recheck. For a critique give precise placement changes and reasons. For production apply them to the requested deliverable. Do not present an automated geometry pass as proof of readability.
