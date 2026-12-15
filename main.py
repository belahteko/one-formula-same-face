#!/usr/bin/env python3
"""Write one reusable face/style/light formula to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = """FACE+STYLE+LIGHT verbatim; slots vary.
FACE NARA-7: Nara,34,Indonesian ferry mechanic; long oval,cheekbones 1.4×jaw,square chin; low straight brows,deep almond eyes 1-width apart,broad nose,full lower lip; 3mm mole L cheek,scar R brow-tail; mid-part black bob behind ears,warm-brown pored skin.
STYLE INK-35: graphic-novel ink,2px contour,flat cel,crosshatch shadow,grain,high contrast; ONLY #0F4C5C #E9A13B #B5502A #F2E8D5.
LIGHT AMBER-L: 3200K key camera-L 45°/30°,teal fill 1:4,amber hair rim,hard shadow,bg −1 stop.
TEMPLATE: POSE={¾,chin level} WARDROBE={teal jacket,rust scarf} CAMERA={85mm,eye-level,waist-up} SCENE={dawn ferry deck}
SCENES,locks: 1 deck/rail-grip 2 engine-room/wrench 3 rooftop-market/basket+laugh; each long oval,L mole,amber key camera-L.
PASS/FAIL—any fail=reroll,locks unedited: almond 1-width eyes? mole L,scar R,cheek/chin ratio? 5 unfused fingers? key L,amber rim? 4 colours,no neon creep? even grain,pored skin?
Swap FACE; STYLE/LIGHT/slots hold any character."""

def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 chars, got {len(ENTRY)}")
    override = os.environ.get("ENTRY_OUT")
    if override:
        out = Path(override)
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    else:
        out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
