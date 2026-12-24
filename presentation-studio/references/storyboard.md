# Build a purposeful motion plan

## Before production

Write one line in the working plan for each transition or teaching beat. Record the question, the evidence needed to answer it, the previous state, the final state, the element that carries the change and the objects that preserve orientation. For a static scene specify why a hold is clearer. Do not manufacture a trivial change to pass validation.

In a science lesson, start with the Moon at first quarter. Ask the audience to predict the next change. Keep the orientation fixed while the illuminated region grows. Allow a pause at full Moon, then reveal the explanation.

## Prepare

Use Python 3 with the standard library. All script paths below are relative to the skill directory. Put generated plans and rehearsal sheets in a task workspace. Use the read-only Inspect command in [windows.md](windows.md), or the slide-composition inspection tool, to identify top-level IDs on the actual saved copy. The helper accepts numeric IDs local to each slide. Check the rendered source and the meaning of the chosen objects.

Adapt [powerpoint-morph-motion-example.json](powerpoint-morph-motion-example.json) to your file. The example assumes an existing two-slide deck, a moving object 2 on both, and a label 3 and trace marker 4 on slide 2. Sample coordinates are illustrative. Use UTF-8 and write the goal, why, states and speaking prompts in the presenter's language.

    python scripts/storyboard.py input.pptx story.json compiled.json

The command checks the story without opening PowerPoint. It writes a new low-level plan plus compiled.cues.txt containing geometry changes, click prompts, times in seconds relative to each click, and paths. Review both before execution. It refuses to overwrite earlier outputs. Run the native helper with compiled.json only when there is motion.

    & .\scripts\animate.ps1 -Source input.pptx -Plan compiled.json -Output animated.pptx

## Story fields

Provide scenes in increasing slide order. Each needs slide, goal, before and after. If neither transition nor cues is specified, the scene is a hold and adds nothing. Existing effects are preserved. Holds do not erase existing motion.

- fixed lists IDs which must not be selected as movement or reveal targets. Check the matching object in the preceding slide visually for positional stability. protect lists stationary obstacles by ID on the destination slide. Their rectangles also exclude the path of moving objects. Use protect for titles, readable labels and sensitive evidence. Do not mark an entire plot as protected if a pointer must travel over it.
- transition is optional. Give seconds, why and pairs. Each pair needs fromId on the immediately preceding slide, toId here and an identity tag in lowercase ASCII letters, digits, underscore or hyphen. Use visualChange to explain a deliberate non-geometric difference, such as a changed crop, when the bounding boxes match. Check the actual difference. The helper cannot infer it. Only the listed destinations receive a new Morph transition. Do not replace an intentional transition by accident.
- cues is an ordered list. Each item has id, effect, trigger, why and seconds. Effects are fade, appear, zoom, wipe or move. Appear is instantaneous. Delay is optional in seconds. Click needs a prompt for the presenter. With starts relative to the previous start. After starts relative to the previous end. Use click, with and after in lowercase. Use with only for synchronized objects communicating the same idea. An initial with can start on entry.
- For move, via is the sequence of destinations. Each can be [x,y] in absolute points from the slide top left, or a numeric shape ID on this slide whose center is the waypoint. Start is the current center and is implicit. Each segment is straight. One continuous path has one duration. If a waypoint needs a reading pause, use separate reveals or plan adjacent states. Do not expect independent timing at individual vertices.
- On slides with existing animation, check the existing order. Use appendReason only after confirming that appending is the right operation. Times shown cover the new sequence only. Use a clean copy for replacing or reordering effects.

## Rhythm and safety

Try 0.25–0.45 seconds for a short reveal, 0.6–1 second for a focused Morph, and around 1–2 seconds for a short trace with turns. Adapt to travel distance, number of bends, audience and magnification. Put a real pause between evidence and inference. Prefer an instructor click over guessed reading time. Avoid loops, rapid blinking and competing screen-wide changes.

Preflight uses axis-aligned envelopes and straight segments to flag conflicts. It checks declared paths and obstacles, not PowerPoint's actual easing, automatic matches, text overflow or curved trajectories. A resize near an edge may give a conservative warning. Use native inspection for inherited placeholders, complex transformations and group members. Do not bypass a conflict by deleting a meaningful protection. Reroute or reposition and check again.
