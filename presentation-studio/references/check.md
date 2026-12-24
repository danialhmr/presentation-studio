# Check a composition

Python 3, standard library only. Paths to the script and [sample plan](slide-composition-example.json) below are relative to this skill folder. Use the actual file path and a plan in the task workspace. Both operations are read-only.

    python scripts/composition.py deck.pptx --slide 2
    python scripts/composition.py deck.pptx layout.json

Without a plan the first command lists top-level shape IDs, z-order and bounds in points from the top left, in slide show order. Omit the slide option for all pages. Bounds are x, y, width and height. Rotation is approximated by the axis-aligned envelope. Identify each shape in a rendered view. Give repeated shapes meaningful names when you author them.

## Decide what to test

Adapt the sample to the specific slide. Put comparable semantic units in each scene. A grouped chart is one unit, and its external callouts are separate units. For an ungrouped diagram, use multiple small scenes covering its major parts. Avoid testing every decorative shape against every chart line. Keep backgrounds and other full-bleed decoration outside the reading order. Repeat a scene for distinct click states using just the visible objects.

- slide uses one-based deck order. goal states the learning point. focus identifies the primary shape. order is the intended reading path by numeric object ID. roles maps each ID string to its job.
- margin and gap are minimum clearances in points. Derive them from the template. tolerance applies to alignment drift and equal spacing. Defaults are zero margin, zero gap and two points tolerance.
- align uses edge left, right, top, bottom, cx or cy. Each entry has ids. For example use {"edge":"right","ids":[5,8,12]} for three Persian labels.
- sequences checks a set of centers in rtl, ltr or down order. Set equalGap to true for regular spacing. Apply ltr to a price axis even on a Persian slide.
- overlays lists approved exceptions only, for example {"front":8,"back":5,"reason":"Label inside the diagram"}. The checker still checks which object is on top.

A nonempty issues array returns status 1. Look for positive evidence in the render before changing an intentional composition. A missing or inherited geometry needs manual inspection, as do group children, font metrics, shadows, master graphics, cropping, connector routing and optical balance. The script never reflows or modifies the deck.
