from pathlib import Path

header = Path("Source/HunterGame/Characters/HunterMonsterBase.h").read_text(encoding="utf-8")
source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
if "void BP_OnMonsterHitStunEnded();" not in header:
    raise SystemExit("Monster must expose a hit-stun-ended Blueprint event")
if "const bool bWasHitStunned = HitStunTimer > 0.0f;" not in source:
    raise SystemExit("Tick must detect when a monster was hit-stunned")
if "if (bWasHitStunned && HitStunTimer <= 0.0f)" not in source:
    raise SystemExit("Monster must detect the exact end of hit-stun")
if "BP_OnMonsterHitStunEnded();" not in source:
    raise SystemExit("Monster must notify its Blueprint when hit-stun ends")
print("Monster hit-stun recovery event checks passed.")
