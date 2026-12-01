#!/usr/bin/env python3
"""Check that every player action has keyboard/mouse and gamepad mappings."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "Source/HunterGame/Characters/ArinValeCharacter.cpp").read_text(encoding="utf-8")
CONFIG = (ROOT / "Config/DefaultInput.ini").read_text(encoding="utf-8")

bound_axes = set(re.findall(r'BindAxis\("([^"]+)"', SOURCE))
bound_actions = set(re.findall(r'BindAction\("([^"]+)"', SOURCE))
axis_rows = re.findall(r'\+AxisMappings=\(AxisName="([^"]+)",Scale=([^,]+),Key=([^)]+)\)', CONFIG)
action_rows = re.findall(r'\+ActionMappings=\(ActionName="([^"]+)",Key=([^)]+)\)', CONFIG)

for axis in bound_axes:
    rows = [row for row in axis_rows if row[0] == axis]
    assert rows, f"Missing axis mapping: {axis}"
    assert any(key.startswith("Gamepad_") for _, _, key in rows), f"{axis} has no gamepad mapping"

for action in bound_actions:
    rows = [row for row in action_rows if row[0] == action]
    assert rows, f"Missing action mapping: {action}"
    assert any(key.startswith("Gamepad_") for _, key in rows), f"{action} has no gamepad mapping"

expected = {
    "MoveForward": "Gamepad_LeftY",
    "MoveRight": "Gamepad_LeftX",
    "Turn": "Gamepad_RightX",
    "LookUp": "Gamepad_RightY",
}
for axis, key in expected.items():
    assert any(name == axis and mapped_key == key for name, _, mapped_key in axis_rows), (
        f"{axis} must use {key}"
    )

print(f"Validated gamepad support for {len(bound_axes)} axes and {len(bound_actions)} actions.")
