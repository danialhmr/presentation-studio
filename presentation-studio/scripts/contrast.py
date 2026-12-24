"""Measure opaque sRGB color pairs. Pass one or more pairs in hex."""
import argparse
import re

def luminance(value):
    if not re.fullmatch(r"#?[0-9A-Fa-f]{6}", value):
        raise ValueError("Expected a six-digit hex color, got " + value)
    rgb = bytes.fromhex(value.lstrip("#"))
    def linear(channel):
        c = channel / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return sum(w * linear(v) for w, v in zip((0.2126, 0.7152, 0.0722), rgb))

def contrast(first, second):
    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", nargs="+")
    args = parser.parse_args()
    if len(args.pairs) % 2:
        parser.error("Enter foreground and background in pairs.")
    for fg, bg in zip(args.pairs[::2], args.pairs[1::2]):
        try:
            ratio = contrast(fg, bg)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"{fg} on {bg}   {ratio:.3f}:1   >=4.5 {ratio >= 4.5}   >=3 {ratio >= 3}")
