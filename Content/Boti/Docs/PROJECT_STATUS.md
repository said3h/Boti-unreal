# Boti Project Status

## Current State

Boti is currently a stable Blueprint-only Unreal Engine 5.7 prototype. The project is set up to open directly without compiling C++.

The first playable area is `M_Boti_Industrial_Arena`, a 50 x 50 meter industrial sci-fi arena with three readable gameplay zones:

- Safe entry area
- Central industrial area
- Dark danger area reserved for future enemies

## What Works

- `Boti.uproject` has no active C++ module.
- `Content/Boti/Maps/M_Boti_Industrial_Arena` is the main playable prototype map.
- `BP_BotiGameMode` and `BP_BotiCharacter` are kept as the active Blueprint gameplay base.
- The Boti materials and arena assets are preserved.
- The project can be tested from Unreal Editor by opening the arena and pressing Play.

## Parked

The C++ Scrap Metal work is parked and should not be reactivated yet. It was removed from the active project path because the priority is to keep Boti easy to open and iterate as a Blueprint project.

Archived cleanup candidates from the first prototype pass were copied locally to:

`_LocalArchive_BotiCleanup_20260516`

This archive is intentionally ignored by Git.

## Current Rules

- Blueprint-only for now.
- Do not add C++ back until the base prototype is stable and Unreal opens reliably.
- Do not add enemies yet.
- Do not add weapons yet.
- Do not add crafting yet.
- Keep `Content/Boti` organized and easy to inspect in the editor.

## Recommended Next Step

Open `Boti.uproject` in Unreal Engine 5.7, load `Content/Boti/Maps/M_Boti_Industrial_Arena`, and do a short Play test focused on movement readability through the three zones. After that, the safest next development step is a small Blueprint-only interaction prototype, not the parked C++ Scrap Metal system.
