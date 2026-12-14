"""The Product Photo Prompt Formula entry.

Writes one reusable fill-in prompt formula plus one filled example
(under 120 words) to entry.txt in the grader's output directory.
"""

import os

TEXT = """FORMULA (swap only [slots]): Studio e-commerce photo of [PRODUCT: material+color+finish], centered on [SURFACE], seamless [BACKGROUND] backdrop; [ANGLE: 45° three-quarter, eye-level]; [LENS: 85mm f/8, all sharp]; [LIGHTING: big softbox upper-left, fill card right, soft shadow beneath]; [STYLE: premium catalog, true color, neutral white balance]; 1:1 crop, fills 80%; no hands, text, logos, props, glare, distortion.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered on pale oak, seamless warm-white backdrop; 45° three-quarter, eye-level; 85mm f/8, all sharp; big softbox upper-left, fill card right, soft shadow beneath; premium catalog, true color, neutral white balance; 1:1 crop, fills 80%; no hands, text, logos, props, glare, distortion.
"""


def validate(text: str) -> str:
    """Enforce the bounty caps: 1-780 characters, under 120 words."""
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry must be 1-780 characters, got {len(text)}")
    if len(text.split()) >= 120:
        raise ValueError(f"entry must be under 120 words, got {len(text.split())}")
    for slot in ("[PRODUCT", "[SURFACE]", "[BACKGROUND]", "[ANGLE:",
                 "[LENS:", "[LIGHTING:", "[STYLE:"):
        if slot not in text:
            raise ValueError(f"formula is missing the {slot} slot")
    if "EXAMPLE:" not in text:
        raise ValueError("entry is missing its filled example")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(TEXT))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
