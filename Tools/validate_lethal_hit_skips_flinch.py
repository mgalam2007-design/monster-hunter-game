from pathlib import Path

source = Path("Source/HunterGame/Characters/HunterMonsterBase.cpp").read_text(encoding="utf-8")
start = source.index("void AHunterMonsterBase::ReceiveHunterDamage")
end = source.index("float AHunterMonsterBase::GetHealthPercent", start)
damage = source[start:end]
health_update = damage.index("CurrentHealth = FMath::Clamp")
flinch_guard = damage.index("if (CurrentHealth > 0.0f)")
flinch_event = damage.index("BP_OnMonsterHitStun(HitStunDuration);")
death_check = damage.index("if (CurrentHealth <= 0.0f)")
if not (health_update < flinch_guard < flinch_event < death_check):
    raise SystemExit("Only surviving monsters should receive a hit-stun animation before the death check")
print("Lethal monster hit reaction checks passed.")
