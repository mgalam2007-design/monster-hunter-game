from pathlib import Path

cpp = Path("Source/HunterGame/Components/HunterInventoryComponent.cpp").read_text(encoding="utf-8")
header = Path("Source/HunterGame/Components/HunterInventoryComponent.h").read_text(encoding="utf-8")
add_start = cpp.index("bool UHunterInventoryComponent::AddItem")
remove_start = cpp.index("bool UHunterInventoryComponent::RemoveItem", add_start)
add = cpp[add_start:remove_start]
restore_start = cpp.index("void UHunterInventoryComponent::RestoreItems")
clear_start = cpp.index("void UHunterInventoryComponent::ClearInventory", restore_start)
restore = cpp[restore_start:clear_start]
checks = {
    "designer-configurable bounded slot count": 'int32 MaxInventorySlots = 60;' in header and 'ClampMax="500"' in header,
    "add operation clamps configured slot limit": "FMath::Clamp(MaxInventorySlots, 1, 500)" in add,
    "add operation preflights required stack count": "RequiredNewStacks" in add and "Items.Num()) + RequiredNewStacks > SafeSlotLimit" in add,
    "restore operation clamps configured slot limit": "FMath::Clamp(MaxInventorySlots, 1, 500)" in restore,
    "restore operation skips entries that exceed slot capacity": "RestoredItems.Num()) + RequiredNewStacks > SafeSlotLimit" in restore,
    "add remains transactional": "Items = MoveTemp(UpdatedItems);" in add,
    "restore commits rebuilt inventory once": "Items = MoveTemp(RestoredItems);" in restore,
}
failed = [name for name, ok in checks.items() if not ok]
if failed:
    raise SystemExit("Inventory capacity validation failed: " + ", ".join(failed))
print(f"Inventory capacity checks passed ({len(checks)} checks)")
