import unreal


PROJECT_PREFIX = "/Game/Boti"
MAP_PATH = f"{PROJECT_PREFIX}/Maps/M_Boti_Industrial_Arena"
THIRD_PERSON_GAME_MODE = "/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C"
BOTI_GAME_MODE = "/Game/Boti/Blueprints/BP_BotiGameMode.BP_BotiGameMode_C"


def log(message):
    unreal.log(f"[Boti Arena Setup] {message}")


def ensure_dirs():
    for path in [
        f"{PROJECT_PREFIX}/Maps",
        f"{PROJECT_PREFIX}/Blueprints",
        f"{PROJECT_PREFIX}/Materials",
        f"{PROJECT_PREFIX}/Props",
        f"{PROJECT_PREFIX}/Characters",
        f"{PROJECT_PREFIX}/UI",
        f"{PROJECT_PREFIX}/Docs",
    ]:
        unreal.EditorAssetLibrary.make_directory(path)


def create_material(name, color, metallic=0.0, roughness=0.65, emissive=None, emissive_strength=0.0):
    package_path = f"{PROJECT_PREFIX}/Materials"
    asset_path = f"{package_path}/{name}"
    existing = unreal.EditorAssetLibrary.load_asset(asset_path)
    if existing:
        return existing

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    material = asset_tools.create_asset(name, package_path, unreal.Material, unreal.MaterialFactoryNew())

    base = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant3Vector, -520, -160)
    base.constant = color
    unreal.MaterialEditingLibrary.connect_material_property(base, "", unreal.MaterialProperty.MP_BASE_COLOR)

    metallic_expr = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant, -520, 20)
    metallic_expr.r = metallic
    unreal.MaterialEditingLibrary.connect_material_property(metallic_expr, "", unreal.MaterialProperty.MP_METALLIC)

    roughness_expr = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant, -520, 180)
    roughness_expr.r = roughness
    unreal.MaterialEditingLibrary.connect_material_property(roughness_expr, "", unreal.MaterialProperty.MP_ROUGHNESS)

    if emissive:
        emissive_color = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant3Vector, -520, 340)
        emissive_color.constant = emissive
        strength = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant, -520, 500)
        strength.r = emissive_strength
        multiply = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionMultiply, -250, 410)
        unreal.MaterialEditingLibrary.connect_material_expressions(emissive_color, "", multiply, "A")
        unreal.MaterialEditingLibrary.connect_material_expressions(strength, "", multiply, "B")
        unreal.MaterialEditingLibrary.connect_material_property(multiply, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)

    unreal.MaterialEditingLibrary.layout_material_expressions(material)
    unreal.EditorAssetLibrary.save_loaded_asset(material)
    return material


def set_label(actor, label):
    try:
        actor.set_actor_label(label, mark_dirty=True)
    except Exception:
        pass


def spawn_cube(label, location, scale, material):
    mesh = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cube.Cube")
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = actor_subsystem.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(*location), unreal.Rotator(0, 0, 0))
    set_label(actor, label)
    actor.static_mesh_component.set_static_mesh(mesh)
    actor.set_actor_scale3d(unreal.Vector(*scale))
    static_mesh_component = actor.static_mesh_component
    static_mesh_component.set_material(0, material)
    return actor


def spawn_light(label, location, color, intensity=240.0, radius=900.0):
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = actor_subsystem.spawn_actor_from_class(unreal.PointLight, unreal.Vector(*location), unreal.Rotator(0, 0, 0))
    set_label(actor, label)
    component = actor.light_component
    component.set_editor_property("intensity", intensity)
    component.set_editor_property("attenuation_radius", radius)
    component.set_editor_property("light_color", color.to_color(True))
    return actor


def spawn_rect_light(label, location, rotation, color, intensity=350.0, width=220.0, height=60.0):
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = actor_subsystem.spawn_actor_from_class(unreal.RectLight, unreal.Vector(*location), unreal.Rotator(*rotation))
    set_label(actor, label)
    component = actor.light_component
    component.set_editor_property("intensity", intensity)
    component.set_editor_property("source_width", width)
    component.set_editor_property("source_height", height)
    component.set_editor_property("light_color", color.to_color(True))
    return actor


def spawn_player_start():
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = actor_subsystem.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(-2100, -1900, 120), unreal.Rotator(0, 45, 0))
    set_label(actor, "PlayerStart_Boti_Test")
    return actor


def configure_world():
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    settings = world.get_world_settings()
    game_mode = unreal.load_class(None, BOTI_GAME_MODE) or unreal.load_class(None, THIRD_PERSON_GAME_MODE)
    if game_mode:
        settings.set_editor_property("default_game_mode", game_mode)


def build_arena():
    log("Loading/creating materials")
    dark_floor = create_material("M_Boti_Dark_Industrial_Floor", unreal.LinearColor(0.055, 0.065, 0.075, 1), 0.15, 0.8)
    safe_floor = create_material("M_Boti_Safe_Entry_Floor", unreal.LinearColor(0.08, 0.105, 0.11, 1), 0.1, 0.68)
    danger_floor = create_material("M_Boti_Danger_Dark_Floor", unreal.LinearColor(0.018, 0.022, 0.028, 1), 0.2, 0.9)
    wall_mat = create_material("M_Boti_Cold_Metal_Wall", unreal.LinearColor(0.11, 0.135, 0.15, 1), 0.35, 0.55)
    obstacle_mat = create_material("M_Boti_Heavy_Industrial_Block", unreal.LinearColor(0.18, 0.19, 0.18, 1), 0.25, 0.7)
    container_mat = create_material("M_Boti_Worn_Container", unreal.LinearColor(0.24, 0.06, 0.05, 1), 0.2, 0.72)
    red_emissive = create_material(
        "M_Boti_Red_Warning_Emissive",
        unreal.LinearColor(0.7, 0.02, 0.01, 1),
        0.0,
        0.25,
        unreal.LinearColor(1.0, 0.02, 0.0, 1),
        8.0,
    )
    cyan_emissive = create_material(
        "M_Boti_Cyan_Guide_Emissive",
        unreal.LinearColor(0.02, 0.34, 0.48, 1),
        0.0,
        0.25,
        unreal.LinearColor(0.02, 0.85, 1.0, 1),
        3.2,
    )

    log("Spawning arena floor and perimeter")
    # 50m x 50m arena. A UE cube is 100uu per side, so scale 50 = 5000uu.
    spawn_cube("Arena_50m_Industrial_Floor", (0, 0, -5), (50, 50, 0.1), dark_floor)
    spawn_cube("Zone_01_Safe_Entry_Floor_12m", (-1700, -1700, 2), (12, 12, 0.06), safe_floor)
    spawn_cube("Zone_02_Central_Industrial_Floor_18m", (0, 0, 4), (18, 18, 0.05), dark_floor)
    spawn_cube("Zone_03_Dark_Danger_Floor_14m", (1550, 1500, 1), (14, 14, 0.05), danger_floor)

    # Low perimeter walls, around 1.6m tall.
    spawn_cube("North_Low_Wall_50m", (0, 2500, 75), (50, 0.4, 1.6), wall_mat)
    spawn_cube("South_Low_Wall_50m", (0, -2500, 75), (50, 0.4, 1.6), wall_mat)
    spawn_cube("East_Low_Wall_50m", (2500, 0, 75), (0.4, 50, 1.6), wall_mat)
    spawn_cube("West_Low_Wall_50m", (-2500, 0, 75), (0.4, 50, 1.6), wall_mat)

    log("Spawning three readable gameplay zones")
    # Safe entry: open, brighter, and readable from spawn.
    spawn_cube("Safe_Entry_Backstop_Wall", (-1700, -2300, 75), (12, 0.35, 1.45), wall_mat)
    spawn_cube("Safe_Entry_Left_Guide_Wall", (-2300, -1700, 55), (0.35, 8.5, 1.1), wall_mat)
    spawn_cube("Safe_Entry_Right_Guide_Wall", (-1050, -1700, 55), (0.35, 5.5, 1.1), wall_mat)
    spawn_cube("Safe_Entry_Cyan_Header", (-1700, -1070, 155), (5.2, 0.14, 0.18), cyan_emissive)

    # Central control-zone platform without gameplay logic yet.
    spawn_cube("Central_Control_Zone_Platform_12m", (0, 0, 20), (12, 12, 0.35), obstacle_mat)
    spawn_cube("Central_Control_Zone_Red_Core", (0, 0, 80), (2.2, 2.2, 0.18), red_emissive)
    spawn_cube("Central_Industrial_North_Rail", (0, 820, 65), (10, 0.28, 1.25), wall_mat)
    spawn_cube("Central_Industrial_South_Rail", (0, -820, 65), (10, 0.28, 1.25), wall_mat)
    spawn_cube("Central_Industrial_West_Rail", (-820, 0, 65), (0.28, 10, 1.25), wall_mat)
    spawn_cube("Central_Industrial_East_Rail", (820, 0, 65), (0.28, 10, 1.25), wall_mat)

    # Dark danger zone: visibly separated, dimmer, and reserved for future enemies.
    spawn_cube("Dark_Danger_Threshold_Left", (900, 980, 80), (0.35, 8.5, 1.6), wall_mat)
    spawn_cube("Dark_Danger_Threshold_Right", (2200, 980, 80), (0.35, 8.5, 1.6), wall_mat)
    spawn_cube("Dark_Danger_Back_Wall", (1550, 2250, 95), (13, 0.35, 1.9), wall_mat)
    spawn_cube("Dark_Danger_Red_Header", (1550, 920, 205), (5, 0.14, 0.25), red_emissive)

    log("Spawning obstacles and containers")
    # Obstacles and simple containers defining readable paths.
    obstacles = [
        ("Entry_Cover_Block_A", (-1220, -940, 70), (2.6, 2.0, 1.4)),
        ("Entry_Cover_Block_B", (-650, -1280, 65), (2.0, 3.0, 1.3)),
        ("Central_Machine_Block_West", (-1160, -170, 95), (3.4, 2.0, 1.9)),
        ("Central_Machine_Block_East", (1160, 240, 95), (3.8, 2.2, 1.9)),
        ("Central_Service_Block_North", (-260, 1350, 60), (2.5, 4.8, 1.2)),
        ("Central_Service_Block_South", (620, -1480, 60), (3.0, 4.2, 1.2)),
        ("Danger_Container_Shadow_A", (1370, 1620, 145), (6, 2.4, 2.9)),
        ("Danger_Container_Shadow_B", (1900, 1360, 145), (4.5, 2.4, 2.9)),
        ("Danger_Container_Shadow_C", (1220, 2050, 145), (4, 2.4, 2.9)),
        ("Central_Container_Row_A", (-1700, 1220, 130), (5.8, 2.4, 2.6)),
        ("Central_Container_Row_B", (1680, -1180, 130), (5.8, 2.4, 2.6)),
    ]
    for label, location, scale in obstacles:
        material = container_mat if "Container" in label else obstacle_mat
        spawn_cube(label, location, scale, material)

    log("Spawning corridor guide walls")
    # Basic corridor hints: waist-high guide walls with open lanes.
    corridors = [
        ("Entry_To_Center_Left_Low_Wall", (-920, -780, 52), (0.32, 7.5, 1.05)),
        ("Entry_To_Center_Right_Low_Wall", (-520, -1050, 52), (0.32, 5.0, 1.05)),
        ("Center_To_Danger_Left_Low_Wall", (960, 910, 52), (0.32, 6.2, 1.05)),
        ("Center_To_Danger_Right_Low_Wall", (1320, 660, 52), (0.32, 5.2, 1.05)),
        ("North_Service_Lane_Blocker", (-420, 1780, 55), (10.2, 0.35, 1.1)),
        ("South_Service_Lane_Blocker", (220, -1780, 55), (10.2, 0.35, 1.1)),
    ]
    for label, location, scale in corridors:
        spawn_cube(label, location, scale, wall_mat)

    log("Spawning industrial lighting")
    # Subtle guide strips indicate the intended walking direction without adding UI.
    guide_strips = [
        ("Guide_Light_Entry_01", (-1650, -1050, 20), (1.0, 0.08, 0.08)),
        ("Guide_Light_Entry_02", (-1220, -760, 20), (1.0, 0.08, 0.08)),
        ("Guide_Light_Entry_03", (-790, -470, 20), (1.0, 0.08, 0.08)),
        ("Guide_Light_Center_01", (-360, -220, 24), (0.9, 0.08, 0.08)),
        ("Guide_Light_Center_02", (360, 220, 24), (0.9, 0.08, 0.08)),
        ("Guide_Light_Danger_01", (760, 520, 20), (0.9, 0.08, 0.08)),
        ("Guide_Light_Danger_02", (1130, 780, 20), (0.9, 0.08, 0.08)),
    ]
    for label, location, scale in guide_strips:
        spawn_cube(label, location, scale, cyan_emissive)

    # Red warning strips and cold overhead lamps.
    for index, (x, y) in enumerate([(-2100, 2100), (2100, 2100), (-2100, -2100), (2100, -2100)], 1):
        spawn_cube(f"Red_Warning_Light_Panel_{index}", (x, y, 190), (1.6, 0.12, 0.25), red_emissive)
        spawn_light(f"Red_Industrial_PointLight_{index}", (x, y, 300), unreal.LinearColor(1.0, 0.03, 0.01, 1), 550, 850)

    spawn_rect_light("Safe_Entry_Cold_Area_Light", (-1700, -1650, 620), (-90, 0, 0), unreal.LinearColor(0.48, 0.78, 1.0, 1), 720, 720, 240)
    spawn_rect_light("Cold_Overhead_Light_Center", (0, 0, 780), (-90, 0, 0), unreal.LinearColor(0.34, 0.58, 1.0, 1), 620, 900, 240)
    spawn_rect_light("Dim_Danger_Overhead_Light", (1550, 1550, 700), (-90, 0, 0), unreal.LinearColor(0.14, 0.23, 0.34, 1), 120, 620, 180)
    spawn_light("Danger_Zone_Red_Warning_Light", (1550, 1020, 280), unreal.LinearColor(1.0, 0.02, 0.0, 1), 390, 720)

    for index, (x, y) in enumerate([(-1460, -940), (-980, -620), (-460, -300), (520, 360), (980, 680)], 1):
        spawn_light(f"Subtle_Cyan_Guide_PointLight_{index}", (x, y, 110), unreal.LinearColor(0.02, 0.6, 0.9, 1), 60, 320)

    log("Spawning fog, skylight and player start")
    # Atmosphere.
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    fog = actor_subsystem.spawn_actor_from_class(unreal.ExponentialHeightFog, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0))
    set_label(fog, "Light_Industrial_Fog")
    fog_component = fog.component
    fog_component.set_editor_property("fog_density", 0.018)
    fog_component.set_editor_property("fog_height_falloff", 0.22)

    sky = actor_subsystem.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 500), unreal.Rotator(0, 0, 0))
    set_label(sky, "Cold_Ambient_SkyLight")
    sky.light_component.set_editor_property("intensity", 0.35)
    sky.light_component.set_editor_property("light_color", unreal.LinearColor(0.38, 0.55, 0.75, 1).to_color(True))

    spawn_player_start()


def main():
    ensure_dirs()
    if unreal.EditorAssetLibrary.does_asset_exist(MAP_PATH):
        unreal.EditorAssetLibrary.delete_asset(MAP_PATH)

    log(f"Creating level {MAP_PATH}")
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    level_subsystem.new_level(MAP_PATH)
    configure_world()
    build_arena()
    log("Saving current level")
    level_subsystem.save_current_level()
    unreal.EditorAssetLibrary.save_directory(PROJECT_PREFIX, only_if_is_dirty=False, recursive=True)
    log("Done")


if __name__ == "__main__":
    main()
