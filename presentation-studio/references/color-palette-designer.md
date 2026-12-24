# Color Palette Designer

## Assign roles

Sample actual theme values and frequently used fills and strokes. Resolve theme tints and transparency against the surface underneath. Distinguish brand colors from incidental photo colors. Assign hex values to canvas, surface, primary text, secondary text, accent, chart series, and any meaningful status. Keep the same meaning across the deck. Preserve explicitly requested mappings. Red and green need labels, line styles, arrows or markers for viewers who cannot distinguish them.

## Check usage

For each recurring combination, give foreground, background, contrast ratio, and intended use. Use the bundled scripts/contrast.py with Python 3 and pairs of six-digit sRGB hex strings. Example command from this skill folder

    python scripts/contrast.py 203B4B FFFFFF 985651 F6DCD2

Aim for at least 4.5 to 1 for ordinary text, 3 to 1 for large text and essential graphical boundaries, with extra contrast for weak projection. A ratio alone cannot certify accessibility. Test the weakest point under a gradient or photograph. For an off-brand result, first adjust the surface or use darker text, retaining the original accent for graphics.

Test a dense chart and a title slide in grayscale and full color. Protect highlights from overuse. If asked to recolor an existing file, change only the requested scope, preserve data mappings and editability, and inspect the target export.
