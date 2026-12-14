#!/usr/bin/env python3
"""Write the product-photo prompt formula entry text."""

import os
import sys

ENTRY = (
    "Template: [PRODUCT] ([material/feature]), centered, 80% of square 1:1 "
    "frame; background: seamless white sweep; lighting: softbox top-left, "
    "white card right, soft contact shadow; camera angle: 3/4 view, "
    "15° above eye level; lens: 85mm, deep focus; style: photorealistic "
    "catalog shot, true color; exact shape/color/label; no people, hands, "
    "props, fake text, logos, watermark.\n"
    "Example: serum bottle (amber glass, dropper cap), centered, 80% "
    "of square 1:1 frame; background: seamless white sweep; lighting: "
    "softbox top-left, white card right, soft contact shadow; camera "
    "angle: 3/4 view, 15° above eye level; lens: 85mm, deep focus; style: "
    "photorealistic catalog shot, true color; exact shape/color/label; "
    "no people, hands, props, fake text, logos, watermark."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_entry(text):
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    lowered = text.lower()
    for label in ("background:", "lighting:", "camera angle:", "lens:", "style:"):
        assert lowered.count(label) == 2, label
    assert "[PRODUCT]" in text
    assert "[material/feature]" in text


def main():
    check_entry(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY


if __name__ == "__main__":
    main()
