import unreal


CHARACTER_SOURCE = "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter"
GAMEMODE_SOURCE = "/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode"
BOTI_CHARACTER = "/Game/Boti/Characters/BP_BotiCharacter"
BOTI_GAMEMODE = "/Game/Boti/Blueprints/BP_BotiGameMode"
BOTI_MAP = "/Game/Boti/Maps/M_Boti_Industrial_Arena"


def log(message):
    unreal.log(f"[Boti Movement Setup] {message}")


def ensure_dirs():
    for path in ["/Game/Boti/Characters", "/Game/Boti/Blueprints", "/Game/Boti/Docs"]:
        unreal.EditorAssetLibrary.make_directory(path)


def duplicate_or_replace(source, destination):
    if unreal.EditorAssetLibrary.does_asset_exist(destination):
        unreal.EditorAssetLibrary.delete_asset(destination)
    if not unreal.EditorAssetLibrary.duplicate_asset(source, destination):
        raise RuntimeError(f"Could not duplicate {source} to {destination}")
    return unreal.EditorAssetLibrary.load_asset(destination)


def get_component_by_name(actor_or_cdo, component_name):
    for component in actor_or_cdo.get_components_by_class(unreal.ActorComponent):
        if component.get_name() == component_name:
            return component
    return None


def set_if_exists(obj, prop, value):
    try:
        obj.set_editor_property(prop, value)
        log(f"{obj.get_name()}.{prop} = {value}")
        return True
    except Exception as exc:
        log(f"Skipped {obj.get_name()}.{prop}: {exc}")
        return False


def configure_character_defaults(character_bp):
    generated_class = character_bp.generated_class()
    cdo = unreal.get_default_object(generated_class)

    movement = get_component_by_name(cdo, "CharMoveComp")
    if not movement:
        raise RuntimeError("Could not find CharMoveComp on BP_BotiCharacter")

    # Arcade but still readable: faster response, good braking, slightly springier jump.
    set_if_exists(movement, "max_walk_speed", 680.0)
    set_if_exists(movement, "max_acceleration", 2600.0)
    set_if_exists(movement, "braking_deceleration_walking", 3200.0)
    set_if_exists(movement, "braking_friction_factor", 1.35)
    set_if_exists(movement, "ground_friction", 9.5)
    set_if_exists(movement, "air_control", 0.62)
    set_if_exists(movement, "jump_z_velocity", 620.0)
    set_if_exists(movement, "gravity_scale", 1.15)
    rotation_rate = unreal.Rotator(0, 0, 0)
    rotation_rate.set_editor_property("yaw", 780.0)
    set_if_exists(movement, "rotation_rate", rotation_rate)
    set_if_exists(movement, "min_analog_walk_speed", 20.0)
    set_if_exists(movement, "perch_radius_threshold", 18.0)
    set_if_exists(movement, "max_step_height", 55.0)

    # Jump responsiveness helpers. These are native Character properties.
    set_if_exists(cdo, "jump_max_hold_time", 0.18)
    set_if_exists(cdo, "jump_max_count", 1)

    # Camera components are Blueprint-created, so update the Blueprint subobject templates.
    subobject_subsystem = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    subobject_library = unreal.SubobjectDataBlueprintFunctionLibrary
    for handle in subobject_subsystem.k2_gather_subobject_data_for_blueprint(character_bp):
        data = subobject_subsystem.k2_find_subobject_data_from_handle(handle)
        component = subobject_library.get_associated_object(data)
        class_name = component.get_class().get_name()
        if class_name == "SpringArmComponent":
            set_if_exists(component, "target_arm_length", 470.0)
            set_if_exists(component, "socket_offset", unreal.Vector(0, 45, 60))
            set_if_exists(component, "b_enable_camera_lag", True)
            set_if_exists(component, "camera_lag_speed", 8.0)
            set_if_exists(component, "b_enable_camera_rotation_lag", True)
            set_if_exists(component, "camera_rotation_lag_speed", 11.0)
            set_if_exists(component, "b_use_camera_lag_substepping", True)
            set_if_exists(component, "camera_lag_max_distance", 120.0)
        if class_name == "CameraComponent":
            set_if_exists(component, "field_of_view", 82.0)

    unreal.BlueprintEditorLibrary.compile_blueprint(character_bp)
    unreal.EditorAssetLibrary.save_loaded_asset(character_bp)


def configure_gamemode_defaults(gamemode_bp):
    generated_class = gamemode_bp.generated_class()
    cdo = unreal.get_default_object(generated_class)
    boti_character_class = unreal.load_class(None, f"{BOTI_CHARACTER}.BP_BotiCharacter_C")
    if not boti_character_class:
        raise RuntimeError("Could not load BP_BotiCharacter_C")
    set_if_exists(cdo, "default_pawn_class", boti_character_class)
    unreal.BlueprintEditorLibrary.compile_blueprint(gamemode_bp)
    unreal.EditorAssetLibrary.save_loaded_asset(gamemode_bp)


def set_project_gamemode():
    log("Project GameMode is configured in Config/DefaultEngine.ini")


def configure_arena_world_settings():
    if not unreal.EditorAssetLibrary.does_asset_exist(BOTI_MAP):
        log("Arena map not found; skipped world settings")
        return
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    level_subsystem.load_level(BOTI_MAP)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    settings = world.get_world_settings()
    boti_gamemode_class = unreal.load_class(None, f"{BOTI_GAMEMODE}.BP_BotiGameMode_C")
    if not boti_gamemode_class:
        raise RuntimeError("Could not load BP_BotiGameMode_C")
    set_if_exists(settings, "default_game_mode", boti_gamemode_class)
    level_subsystem.save_current_level()


def main():
    ensure_dirs()
    log("Creating Boti character and game mode Blueprints")
    character_bp = duplicate_or_replace(CHARACTER_SOURCE, BOTI_CHARACTER)
    gamemode_bp = duplicate_or_replace(GAMEMODE_SOURCE, BOTI_GAMEMODE)
    configure_character_defaults(character_bp)
    configure_gamemode_defaults(gamemode_bp)
    configure_arena_world_settings()
    unreal.EditorAssetLibrary.save_directory("/Game/Boti", only_if_is_dirty=False, recursive=True)
    log("Done")


if __name__ == "__main__":
    main()
