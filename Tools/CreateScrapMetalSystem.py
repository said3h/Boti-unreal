import unreal
import os

RESULTS_FILE = "C:/Users/Said-/Documents/Unreal Projects/Boti/Tools/scrap_results.txt"

def log(msg):
    unreal.log(f"[ScrapMetal] {msg}")

def main():
    results = []
    results.append("=== ScrapMetal System Setup ===")

    PROJECT_PREFIX = "/Game/Boti"
    BOTI_MAP = f"{PROJECT_PREFIX}/Maps/M_Boti_Industrial_Arena"
    SCRAP_BP = f"{PROJECT_PREFIX}/Blueprints/BP_ScrapMetal"
    BOTI_CHARACTER = f"{PROJECT_PREFIX}/Characters/BP_BotiCharacter"

    # 1. Create directories
    for path in [
        f"{PROJECT_PREFIX}/Blueprints",
        f"{PROJECT_PREFIX}/Props",
        f"{PROJECT_PREFIX}/UI",
        f"{PROJECT_PREFIX}/Docs",
    ]:
        unreal.EditorAssetLibrary.make_directory(path)
    results.append("Created directories")

    # 2. Create BP_BotiInventory
    INVENTORY_BP = f"{PROJECT_PREFIX}/Blueprints/BP_BotiInventory"
    if not unreal.EditorAssetLibrary.does_asset_exist(INVENTORY_BP):
        asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        bp = asset_tools.create_asset(
            "BP_BotiInventory",
            f"{PROJECT_PREFIX}/Blueprints",
            unreal.Blueprint,
            unreal.BlueprintFactoryNew(),
        )
        unreal.EditorAssetLibrary.save_loaded_asset(bp)
        results.append("Created BP_BotiInventory")
    else:
        results.append("BP_BotiInventory already exists")

    # 3. Create BP_ScrapMetal (empty Blueprint)
    if not unreal.EditorAssetLibrary.does_asset_exist(SCRAP_BP):
        asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        bp = asset_tools.create_asset(
            "BP_ScrapMetal",
            f"{PROJECT_PREFIX}/Blueprints",
            unreal.Blueprint,
            unreal.BlueprintFactoryNew(),
        )
        unreal.EditorAssetLibrary.save_loaded_asset(bp)
        results.append("Created BP_ScrapMetal (empty Blueprint)")
    else:
        results.append("BP_ScrapMetal already exists")

    # 4. Create BP_BotiGameInstance
    GI_BP = f"{PROJECT_PREFIX}/Blueprints/BP_BotiGameInstance"
    if not unreal.EditorAssetLibrary.does_asset_exist(GI_BP):
        asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        gi = asset_tools.create_asset(
            "BP_BotiGameInstance",
            f"{PROJECT_PREFIX}/Blueprints",
            unreal.Blueprint,
            unreal.BlueprintFactoryNew(),
        )
        unreal.EditorAssetLibrary.save_loaded_asset(gi)
        results.append("Created BP_BotiGameInstance")
    else:
        results.append("BP_BotiGameInstance already exists")

    # 5. Tag BP_ScrapMetal CDO with "ScrapMetal"
    scrap_bp = unreal.EditorAssetLibrary.load_asset(SCRAP_BP)
    if scrap_bp:
        try:
            cdo = unreal.get_default_object(scrap_bp.get_class())
            tags = list(cdo.get_editor_property("actor_tags") or [])
            if "ScrapMetal" not in tags:
                tags.append("ScrapMetal")
                cdo.set_editor_property("actor_tags", tags)
            unreal.EditorAssetLibrary.save_loaded_asset(scrap_bp)
            results.append("Tagged BP_ScrapMetal CDO with 'ScrapMetal'")
        except Exception as e:
            results.append(f"ERROR tagging BP_ScrapMetal: {e}")

    # 6. Tag BP_BotiCharacter CDO with "CanCollectScrap"
    char_bp = unreal.EditorAssetLibrary.load_asset(BOTI_CHARACTER)
    if char_bp:
        try:
            cdo = unreal.get_default_object(char_bp.get_class())
            tags = list(cdo.get_editor_property("actor_tags") or [])
            if "CanCollectScrap" not in tags:
                tags.append("CanCollectScrap")
                cdo.set_editor_property("actor_tags", tags)
            unreal.EditorAssetLibrary.save_loaded_asset(char_bp)
            results.append("Tagged BP_BotiCharacter CDO with 'CanCollectScrap'")
        except Exception as e:
            results.append(f"ERROR tagging BP_BotiCharacter: {e}")
    else:
        results.append("ERROR: Could not load BP_BotiCharacter")

    # 7. Place ScrapMetal actors in arena
    SCRAP_LOCATIONS = [
        (-1600, -1400, 25),
        (-1000, -900, 25),
        (-500, -500, 25),
        (0, 0, 60),
        (600, -800, 25),
        (-800, 400, 25),
        (800, 300, 25),
        (1500, 1400, 25),
        (1900, 1000, 25),
        (1200, 1800, 25),
    ]

    if not unreal.EditorAssetLibrary.does_asset_exist(BOTI_MAP):
        results.append(f"ERROR: Map not found: {BOTI_MAP}")
    else:
        level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
        actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
        level_subsystem.load_level(BOTI_MAP)

        scrap_class = unreal.load_class(None, f"{SCRAP_BP}.BP_ScrapMetal_C")
        if not scrap_class:
            scrap_class = unreal.load_class(None, f"{SCRAP_BP}")
        if not scrap_class:
            results.append("ERROR: Could not load BP_ScrapMetal class")
            results.append("  FIX: Open BP_ScrapMetal in Editor, add components, compile, save")
        else:
            spawned = 0
            for i, (x, y, z) in enumerate(SCRAP_LOCATIONS, 1):
                try:
                    actor = actor_subsystem.spawn_actor_from_class(
                        scrap_class,
                        unreal.Vector(x, y, z),
                        unreal.Rotator(0, i * 36, 0),
                    )
                    if actor:
                        actor.set_actor_label(f"ScrapMetal_{i:02d}")
                        tags = list(actor.get_editor_property("actor_tags") or [])
                        if "ScrapMetal" not in tags:
                            tags.append("ScrapMetal")
                            actor.set_editor_property("actor_tags", tags)
                        spawned += 1
                except Exception as e:
                    results.append(f"Error spawning ScrapMetal_{i}: {e}")

            results.append(f"Placed {spawned} ScrapMetal actors in arena")
            level_subsystem.save_current_level()

    # 8. Save all
    unreal.EditorAssetLibrary.save_directory(
        PROJECT_PREFIX, only_if_is_dirty=False, recursive=True
    )
    results.append("=== Setup Complete ===")

    # Write results to file
    with open(RESULTS_FILE, "w") as f:
        for line in results:
            f.write(line + "\n")

    log("Results written to " + RESULTS_FILE)

if __name__ == "__main__":
    main()