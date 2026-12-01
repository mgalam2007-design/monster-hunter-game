from pathlib import Path

source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
if "const bool bWasAlreadyHitStunned = HitStunTimer > 0.0f;" not in source:
    raise SystemExit("Repeated hits must detect an already active hit-stun")
if "if (HitStunDuration > 0.0f && !bWasAlreadyHitStunned)" not in source:
    raise SystemExit("The flinch animation event must not restart on every hit during active stun")
if "HitStunTimer = FMath::Max(HitStunTimer, HitStunDuration);" not in source:
    raise SystemExit("Repeated hits must preserve the longer remaining hit-stun")
print("Monster hit-stun event retrigger checks passed.")
