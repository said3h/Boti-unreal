import unreal

PROJECT_PREFIX = "/Game/Boti"
BOTI_MAP = f"{PROJECT_PREFIX}/Maps/M_Boti_Industrial_Arena"


def log(msg):
    unreal.log(f"[ScrapMetal Verify] {msg}")


level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

if not unreal.EditorAssetLibrary.does_asset_exist(BOTI_MAP):
    raise RuntimeError(f"Missing map: {BOTI_MAP}")

level_subsystem.load_level(BOTI_MAP)

# Check for ScrapMetal actors placed in the map
all_actors = actor_subsystem.get_all_level_actors()
scrap_actors = [a for a in all_actors if a.get_actor_label().startswith("ScrapMetal_")]
log(f"Map: {BOTI_MAP}")
log(f"Total actors in level: {len(all_actors)}")
log(f"ScrapMetal actors found: {len(scrap_actors)}")

for actor in scrap_actors:
    loc = actor.get_actor_location()
    log(f"  {actor.get_actor_label()} at ({loc.x:.0f}, {loc.y:.0f}, {loc.z:.0f})")

if len(scrap_actors) < 8:
    raise RuntimeError(f"Expected at least 8 ScrapMetal actors, found {len(scrap_actors)}")

# Verify tags
tagged_scrap = [a for a in scrap_actors if "ScrapMetal" in (a.get_editor_property("actor_tags") or [])]
log(f"Tagged ScrapMetal actors: {len(tagged_scrap)}")

# Check Blueprints exist
for bp_path in [
    f"{PROJECT_PREFIX}/Blueprints/BP_ScrapMetal",
    f"{PROJECT_PREFIX}/Blueprints/BP_BotiInventory",
    f"{PROJECT_PREFIX}/Blueprints/BP_BotiGameInstance",
]:
    exists = unreal.EditorAssetLibrary.does_asset_exist(bp_path)
    log(f"Blueprint {bp_path.split('/')[-1]}: {'Found' if exists else 'MISSING'}")

log("Scrap metal system verification complete.")