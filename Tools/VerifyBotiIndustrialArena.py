import unreal

MAP_PATH = "/Game/Boti/Maps/M_Boti_Industrial_Arena"

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

if not unreal.EditorAssetLibrary.does_asset_exist(MAP_PATH):
    raise RuntimeError(f"Missing map asset: {MAP_PATH}")

level_subsystem.load_level(MAP_PATH)
actors = actor_subsystem.get_all_level_actors()
labels = [actor.get_actor_label() for actor in actors]

required = [
    "Arena_50m_Industrial_Floor",
    "Zone_01_Safe_Entry_Floor_12m",
    "Zone_02_Central_Industrial_Floor_18m",
    "Zone_03_Dark_Danger_Floor_14m",
    "Central_Control_Zone_Platform_12m",
    "Safe_Entry_Cold_Area_Light",
    "Dim_Danger_Overhead_Light",
    "Danger_Zone_Red_Warning_Light",
    "Guide_Light_Entry_01",
    "Guide_Light_Danger_02",
    "PlayerStart_Boti_Test",
    "Light_Industrial_Fog",
    "Cold_Ambient_SkyLight",
]

missing = [label for label in required if label not in labels]
if missing:
    raise RuntimeError(f"Missing required actors: {missing}")

unreal.log(f"[Boti Verify] Map loaded: {MAP_PATH}")
unreal.log(f"[Boti Verify] Actor count: {len(actors)}")
unreal.log("[Boti Verify] Required actors found")
