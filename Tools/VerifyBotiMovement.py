import unreal


def assert_close(name, actual, expected, tolerance=0.01):
    if abs(float(actual) - float(expected)) > tolerance:
        raise RuntimeError(f"{name}: expected {expected}, got {actual}")
    unreal.log(f"[Boti Movement Verify] {name}: {actual}")


def find_component(actor, class_name):
    for component in actor.get_components_by_class(unreal.ActorComponent):
        if component.get_class().get_name() == class_name:
            return component
    raise RuntimeError(f"Missing component class: {class_name}")


level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
level_subsystem.load_level("/Game/Boti/Maps/M_Boti_Industrial_Arena")

world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
world_gamemode = world.get_world_settings().get_editor_property("default_game_mode")
unreal.log(f"[Boti Movement Verify] Arena GameMode: {world_gamemode.get_path_name()}")
if "BP_BotiGameMode_C" not in world_gamemode.get_path_name():
    raise RuntimeError("Arena is not using BP_BotiGameMode")

boti_class = unreal.load_class(None, "/Game/Boti/Characters/BP_BotiCharacter.BP_BotiCharacter_C")
actor = actor_subsystem.spawn_actor_from_class(boti_class, unreal.Vector(0, 0, 200), unreal.Rotator(0, 0, 0))

movement = find_component(actor, "CharacterMovementComponent")
assert_close("MaxWalkSpeed", movement.get_editor_property("max_walk_speed"), 680)
assert_close("MaxAcceleration", movement.get_editor_property("max_acceleration"), 2600)
assert_close("BrakingDecelerationWalking", movement.get_editor_property("braking_deceleration_walking"), 3200)
assert_close("GroundFriction", movement.get_editor_property("ground_friction"), 9.5)
assert_close("AirControl", movement.get_editor_property("air_control"), 0.62)
assert_close("JumpZVelocity", movement.get_editor_property("jump_z_velocity"), 620)
assert_close("GravityScale", movement.get_editor_property("gravity_scale"), 1.15)
rotation_rate = movement.get_editor_property("rotation_rate")
assert_close("RotationRateYaw", rotation_rate.yaw, 780)

spring_arm = find_component(actor, "SpringArmComponent")
camera = find_component(actor, "CameraComponent")
assert_close("CameraTargetArmLength", spring_arm.get_editor_property("target_arm_length"), 470)
assert_close("CameraLagSpeed", spring_arm.get_editor_property("camera_lag_speed"), 8)
assert_close("CameraRotationLagSpeed", spring_arm.get_editor_property("camera_rotation_lag_speed"), 11)
assert_close("CameraFOV", camera.get_editor_property("field_of_view"), 82)

actor_subsystem.destroy_actor(actor)
unreal.log("[Boti Movement Verify] Required movement values found")
