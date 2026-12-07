from pathlib import Path

root = Path("Source/HunterGame/Characters")
source = (root / "ArinProgressionComponent.cpp").read_text(encoding="utf-8")
header = (root / "ArinProgressionComponent.h").read_text(encoding="utf-8")
normalize_start = source.index("void UArinProgressionComponent::NormalizeStageProfiles")
normalize_end = source.index("void UArinProgressionComponent::AddExperience", normalize_start)
normalize = source[normalize_start:normalize_end]
checks = {
    "normalization runs at BeginPlay": "NormalizeStageProfiles();" in source[source.index("void UArinProgressionComponent::BeginPlay"):normalize_start],
    "profile count is bounded to the five evolution stages": "StageProfiles.SetNum(FMath::Min(StageProfiles.Num(), 5));" in normalize,
    "experience thresholds cannot decrease": "FMath::Max(PreviousThreshold, Profile.RequiredExperience)" in normalize,
    "health multiplier rejects non-finite values": "FMath::IsFinite(Profile.HealthMultiplier)" in normalize,
    "damage multiplier rejects non-finite values": "FMath::IsFinite(Profile.DamageMultiplier)" in normalize,
    "movement multiplier rejects non-finite values": "FMath::IsFinite(Profile.MovementMultiplier)" in normalize,
    "BeginPlay override is declared": "virtual void BeginPlay() override;" in header,
    "normalizer is declared": "void NormalizeStageProfiles();" in header,
}
failed = [name for name, passed in checks.items() if not passed]
if failed:
    raise SystemExit("Progression profile validation failed: " + ", ".join(failed))
print(f"Arin progression profile normalization checks passed ({len(checks)} checks)")
