#!/usr/bin/env python3
"""Static checks for Arin consumable and death-state input safeguards."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Source/HunterGame/Characters/ArinValeCharacter.cpp"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    start = source.find("void AArinValeCharacter::UseConsumable()")
    end = source.find("void AArinValeCharacter::ToggleInventoryMenu()", start)
    if start < 0 or end < 0:
        fail("could not locate consumable and inventory-menu functions")
    consumable = source[start:end]

    remove = consumable.find("InventoryComponent->RemoveItem(Item.ItemId, 1)")
    heal = consumable.find("HealthComponent->Heal(Item.HealthRestoreAmount)")
    energy = consumable.find("AbilityComponent->RestoreEnergy(Item.EnergyRestoreAmount)")
    if min(remove, heal, energy) < 0:
        fail("consumable removal and restoration calls must all be present")
    if not remove < heal or not remove < energy:
        fail("consumable must be removed before health or energy is granted")
    if "if (!InventoryComponent->RemoveItem(Item.ItemId, 1))" not in consumable:
        fail("failed consumable removal must abort the effect")

    menu_start = end
    menu_end = source.find("void AArinValeCharacter::HandleArinDeath()", menu_start)
    menu = source[menu_start:menu_end]
    if "HealthComponent->IsDead()" not in menu or "bRespawnPending" not in menu:
        fail("inventory menu must remain unavailable while dead or respawning")

    jump_binding = 'PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &AArinValeCharacter::JumpArin);'
    if jump_binding not in source:
        fail("jump input must route through Arin's death-state guard")
    jump_start = source.find("void AArinValeCharacter::JumpArin()")
    jump_end = source.find("void AArinValeCharacter::MoveForward", jump_start)
    if jump_start < 0 or jump_end < 0:
        fail("could not locate guarded jump handler")
    jump_handler = source[jump_start:jump_end]
    if "HealthComponent->IsDead()" not in jump_handler or "bRespawnPending" not in jump_handler or "Jump();" not in jump_handler:
        fail("jump handler must reject dead/respawning Arin before jumping")

    death_start = source.find("void AArinValeCharacter::HandleArinDeath()")
    death_end = source.find("void AArinValeCharacter::RespawnAtLastCheckpoint()", death_start)
    if death_start < 0 or death_end < 0:
        fail("could not locate death handler")
    death_handler = source[death_start:death_end]
    if "bRespawnPending = true;" not in death_handler or "StopSprint();" not in death_handler:
        fail("death handler must immediately restore default walk speed")

    print("Validated consume-before-effect behavior, inventory guard and dead/respawn jump protection.")


if __name__ == "__main__":
    main()
