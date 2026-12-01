from pathlib import Path

header = Path("Source/HunterGame/Characters/HunterMonsterBase.h").read_text(encoding="utf-8")
source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
checks = {
    "configurable hit-stun property": 'float HitStunDuration = 0.18f;' in header,
    "hit-stun duration is clamped": 'FMath::Clamp(HitStunDuration, 0.0f, 1.0f)' in source,
    "hit-stun timer decreases each tick": 'HitStunTimer = FMath::Max(0.0f, HitStunTimer - DeltaSeconds);' in source,
    "damage applies hit-stun": 'HitStunTimer = FMath::Max(HitStunTimer, HitStunDuration);' in source,
    "stun stops AI movement": 'if (HitStunTimer > 0.0f)' in source and 'AI->StopMovement();' in source,
}
failed = [name for name, ok in checks.items() if not ok]
if failed:
    raise SystemExit("Missing hit-stun behavior: " + ", ".join(failed))
print("Monster hit-stun response checks passed.")
