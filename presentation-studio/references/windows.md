# Native PowerPoint helper for Windows

Use the installed desktop PowerPoint application and PowerShell with a saved PPTX file. Use the paths below relative to the skill directory or resolve the helper's absolute path. Store plans and output in the task workspace. The helper opens the source read-only with a hidden presentation window and leaves the user's PowerPoint application running. It does not modify an open source. Use a separate working copy.

## Inspect

    & .\scripts\animate.ps1 -Source 'C:\project\input.pptx' -Inspect

Read the returned slide numbers, numeric top-level shape IDs, names, existing transition codes and effect counts. Shape IDs are local to each slide. Verify visually which object each ID represents. Geometry is in points. Groups are addressed as whole objects. A changed deck needs fresh IDs.

## Apply

For new work, compile a [storyboard](storyboard.md) first. The example below documents the older low-level format, still accepted for compatibility. Example for a two-slide deck where the same cursor has different positions and the second slide has two additional objects

```json
{
  "morph": [
    {"to":2,"seconds":0.85,"pairs":[{"fromId":2,"toId":2,"tag":"cursor"}]}
  ],
  "animations": [
    {"slide":2,"id":3,"effect":"fade","trigger":"click","seconds":0.4},
    {"slide":2,"id":4,"effect":"move","trigger":"after","seconds":0.7,"delay":0.15,"dx":144,"dy":-54}
  ]
}
```

    & .\scripts\animate.ps1 -Source 'C:\project\input.pptx' -Plan 'C:\project\plan.json' -Output 'C:\project\animated.pptx'

Both arrays are required. Use an empty array for unused features. The helper adds no slides. Each Morph maps the preceding slide to an existing destination. A pair renames both objects with the matching !! prefix. Use unique ASCII tags of up to 55 letters, digits, underscores or hyphens. Use the same tag across a chain of adjacent matches. Replacing a transition is intentional only on listed destinations. Check dependencies on old names. Choose simple, compatible objects. The helper rejects some unsupported types and mismatched shape types.

Effects are appended to the main sequence in plan order. Use fade, appear, wipe, zoom or move. The triggers click, with and after correspond to On Click, With Previous and After Previous. Delay is optional in seconds. Provide a positive duration in seconds for all effects except appear. The helper accepts either a single straight segment or an ordered points array of dx and dy objects for a continuous path. Each pair is an offset from the original center, not from the previous waypoint. Use dx in points to the right and dy in points down, relative to the resting position. Negative numbers reverse direction. Use one move per object. Review rotations and group bounds visually. For exits, curved paths, shape-click triggers or editing an existing timeline, use the native animation controls instead of appending duplicates.

## Check

Inspect the output again and compare counts with the original. A Morph transition has code 3954. In the saved slide XML check morph byObject, timing, shape targets and animMotion. Path offsets are normalized to slide width and height. With a 720 by 540 point slide, the example displacement becomes 0.2 and -0.1. Re-run from a clean working copy when revising. Keep the earlier version intact.

Microsoft references include [Morph matching](https://support.microsoft.com/en-us/powerpoint/morph-transition-tips-and-tricks), [Sequence.AddEffect](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.sequence.addeffect) and [effect types](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.msoanimeffect).
