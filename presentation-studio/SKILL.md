---
name: presentation-studio
description: "استودیوی ارائه برای ساخت، بازطراحی و ارزیابی پاورپوینت، اسلاید فارسی و راست‌چین، ارائه دفاع، اینفوگرافیک، نمودار و انیمیشن آموزشی. Use for source-to-deck production, template matching, presentation storytelling, slide composition, RTL typography, native PowerPoint Morph and motion, or slide review."
---

# استودیوی ارائه | Presentation Studio

## Coordinate the request

Treat this as one skill. The fifteen linked guides and the coordination workflow here form the complete studio. No separately installed specialist skills are required. Resolve script paths from the directory containing this file and put generated files in the task workspace. Follow links only when their subject applies. If asked for the whole studio, consider all disciplines, then apply those that improve this specific project.

Identify the requested output, audience, language, slide count including cover and close, template fidelity, fonts, motion and delivery formats. Carry forward approved choices for the same project. Keep an outline, prompt, critique or targeted edit within the requested scope. For revisions, preserve unaffected content, note pages, chart data, links, credits and existing animation. Work from a copy.

Use the requested app when available. Verify capabilities, format limits and any relevant credit use before generation. Avoid duplicate generations or unrelated uploads. Preserve advanced features in the editable file when possible and explain differences between app output, local edits and exports.

## Plan one presentation

1. Map the evidence. Use [storytelling](references/storytelling.md) to turn the source into a sequence of claims and questions. Keep one working map of slide number, takeaway, source location, visual, layout, notes and optional reveal. Reconcile totals, units and dates. Flag unresolved conflicts. In proposals, distinguish planned tests, illustrative mechanisms and measured findings.
2. When given an example or template, inspect it with [template analysis](references/template-analyzer.md) before choosing a visual direction. For a redesign, identify what should stay and what may change.
3. Choose a subject-specific motif with [art direction](references/art-director.md), assign functional colors with [palette and contrast](references/color-palette-designer.md), and plan contextual [backgrounds](references/background-designer.md). Test a cover, a dense slide and a teaching slide when scaling a new style.
4. Use [presentation design](references/presentation-designer.md) for layout choice and [slide composition](references/slide-composition.md) for object positions, reading order, focal points and movement space. For Persian, apply both [RTL layout](references/persian-slide-layout.md) and [Persian typography](references/persian-typography.md). Respect the requested font. Keep data axes and mixed-script runs in their meaningful direction.
5. Choose [infographics](references/infographic-designer.md) for relationships and processes, [data visualization](references/data-visualization.md) for quantitative evidence and [financial charts](references/financial-chart-designer.md) for market-specific graphics. Use only supported numbers. A project budget usually needs a comparison chart.

## Build, rehearse and deliver

- For transitions, object paths and timed reveals, follow [PowerPoint Morph and motion](references/powerpoint-morph-motion.md). Decide what changes, what stays fixed and when the presenter pauses. Inspect actual object IDs after layout changes. Compile the storyboard against that same file before applying effects.
- For continuous motion inside a slide, follow [mechanism animation](references/powerpoint-mechanism-animation.md). Keep the same geometry for presenter-controlled steps and the loop. If using both methods, embed the loop before finalizing object IDs. Preserve an explanatory static frame for PDF.
- Finish with [slide quality review](references/slide-quality-reviewer.md). Check actual renders, page count, evidence, editability, RTL and fonts. Rehearse motion separately where possible. Recheck after fixes and distinguish live playback from file inspection. Deliver the requested artifacts with material assumptions and limitations.

Python 3 runs the geometry, contrast and storyboard tools. The GIF helper also uses Pillow. The native animation helper uses Windows PowerShell and desktop PowerPoint. Use an available compatible workflow if a helper is unavailable and disclose any lost functionality.

