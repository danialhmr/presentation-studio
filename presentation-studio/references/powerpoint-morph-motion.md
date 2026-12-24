# PowerPoint Morph & Motion

## Direct attention before choosing effects

Start with a question for each scene. What should the viewer be able to point to, compare or predict after the change? Record the visible starting state, the new information, where attention should land and which reference must remain still. Coordinate these roles with slide-composition if available. If the viewer learns nothing from a movement, keep that part still. Do not add Morph everywhere for coverage or match decorative tokens solely to obtain a transition.

For each scene map the teaching point to a single dominant action. Stage supporting labels after attention lands. Use the user's requested pace. For a live lesson, wait for a click before revealing the answer to a question. For self-running slides explicitly plan dwell time and preserve playback settings outside the request. Preserve the original, the intended count and the requested format.

## Choose the mechanism

| Purpose | Motion direction | Keep fixed |
| --- | --- | --- |
| Locate a detail | Carry the same focus marker between views or expand the relevant region. Leave an overview if the audience could get lost. | Landmark, heading or time scale |
| Compare states | Match corresponding objects by identity and change only relevant position, size or emphasis. | Axes, units, reference baseline |
| Follow a process | Trace a path through real checkpoints, then reveal the conclusion. | Diagram, underlying observations |
| Invite prediction | Show the question, pause for the class, reveal evidence, then explain it. | Question and existing context |
| Change subject | Use a cut or restrained fade unless a real shared object connects the two ideas. | Reading orientation |

Use Morph by Object on the destination slide of an adjacent pair for shared identity across slides. Use the animation timeline for actions on one slide. Assign the same unique !! name to both matched objects, keeping identities stable across chains. Do not sacrifice accurate data to manufacture continuity. A new observation is a new object. Use the same candle across slides only when it represents the same timestamp or an explicitly aligned schematic. On historical data, move a separate pointer. Never interpolate two unrelated real charts as if one evolved into the other.

## Plan, check, then execute

For native PPTX work, read [the storyboard guide](storyboard.md) and use scripts/storyboard.py to compile the scene plan and a presenter cue sheet before applying effects. Keep these working files outside the deliverables unless requested. Read [the native helper guide](windows.md) for scripts/animate.ps1 on Windows. If the environment cannot run the helpers, retain the same planning checks and use available native controls. State any unsupported effects. A cue sheet alone does not implement an animation.

Inspect the actual object IDs and existing timeline first. Place labels and reserve movement corridors before finalizing geometry. Resolve mandatory font, RTL and layout fixes first. Generate and review the plan on the final source copy, then apply it once. Recompile after any shape or slide edits. A plan from a previous deck is unsafe to reuse without remapping IDs. Keep names referenced by macros or external automation intact unless changes are authorized.

For Persian text, move whole phrases or groups, keep shaping intact and reveal explanatory columns in reading order. Respect the actual data direction. Do not split letters into independently flying glyphs. Preserve existing slide advances, hyperlinks, notes and any required credits.

## Rehearse the result

Reopen the saved file. Confirm Morph and unique shared names on intended pairs. Check motion paths, triggers, delays, click counts, and the end of every teaching sequence. Check for unintended automatic matching, simultaneous competing movements, a new slide jumping from the previous pointer endpoint, and any data hidden after the final click. Check readability of static exports separately.

Run the slideshow from the slide before a transition when possible. Test forward and backward navigation and actual presenter pauses. If only file structure and rendering were checked, disclose that. Never claim a static rendering verifies motion. For reduced motion, keep the same information accessible in the resting layout and substitute click reveals or a direct cut where appropriate.
