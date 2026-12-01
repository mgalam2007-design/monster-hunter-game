#!/usr/bin/env python3
"""Ensure melee traces sample intermediate blade poses between frames."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Source/HunterGame/Components/HunterWeaponTraceComponent.cpp"
source = SOURCE.read_text(encoding="utf-8")

required = (
    "FMath::Lerp(PreviousBase, CurrentBase, 0.25f)",
    "FMath::Lerp(PreviousTip, CurrentTip, 0.25f)",
    "FMath::Lerp(PreviousBase, CurrentBase, 0.50f)",
    "FMath::Lerp(PreviousTip, CurrentTip, 0.50f)",
    "FMath::Lerp(PreviousBase, CurrentBase, 0.75f)",
    "FMath::Lerp(PreviousTip, CurrentTip, 0.75f)",
    "{ QuarterTimeBase, QuarterTimeTip }",
    "{ MidTimeBase, MidTimeTip }",
    "{ ThreeQuarterTimeBase, ThreeQuarterTimeTip }",
)
missing = [token for token in required if token not in source]
if missing:
    print("Missing temporal blade sweep coverage: " + ", ".join(missing), file=sys.stderr)
    raise SystemExit(1)

print("Validated blade-volume sweeps at 25%, 50% and 75% of the frame interval.")
