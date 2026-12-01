from pathlib import Path

header = Path("Source/HunterGame/Characters/HunterMonsterBase.h").read_text(encoding="utf-8")
source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
if "void BP_OnMonsterHitStun(float StunDuration);" not in header:
    raise SystemExit("Monster must expose a Blueprint hit-stun animation event")
if "BP_OnMonsterHitStun(HitStunDuration);" not in source:
    raise SystemExit("Monster damage must trigger the Blueprint hit-stun event")
if "if (HitStunDuration > 0.0f)" not in source:
    raise SystemExit("Blueprint hit-stun event must not fire for disabled hit-stun")
print("Monster Blueprint hit reaction checks passed.")
