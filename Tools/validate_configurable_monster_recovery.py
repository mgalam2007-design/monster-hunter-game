from pathlib import Path

header = Path("Source/HunterGame/Characters/HunterMonsterBase.h").read_text(encoding="utf-8")
source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
if "float InterruptedAttackRecovery = 0.35f;" not in header:
    raise SystemExit("Monster interrupted recovery must be configurable per monster type")
if "FMath::Clamp(InterruptedAttackRecovery, 0.05f, 2.0f)" not in source:
    raise SystemExit("Monster interrupted recovery must be clamped to a safe range")
if "AttackTimer = FMath::Max(AttackTimer, InterruptedAttackRecovery);" not in source:
    raise SystemExit("Interrupted monster attack must use its configured recovery")
print("Configurable monster recovery checks passed.")
