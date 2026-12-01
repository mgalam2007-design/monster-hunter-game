from pathlib import Path

source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
start = source.index("void AHunterMonsterBase::ReceiveHunterDamage")
end = source.index("void AHunterMonsterBase::", start + 10)
damage = source[start:end]
if "AttackTimer = FMath::Max(AttackTimer, InterruptedAttackRecovery);" not in damage and "AttackTimer = FMath::Max(AttackTimer, 0.35f);" not in damage:
    raise SystemExit("Interrupted monster attack must receive its minimum recovery cooldown")
if "AttackTimer = FMath::Min(AttackTimer, 0.25f);" in damage:
    raise SystemExit("Interrupted monster attack must not immediately reset an expired cooldown to zero")
print("Monster interrupted-attack recovery checks passed.")
