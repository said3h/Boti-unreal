import unreal

asset = unreal.EditorAssetLibrary.load_asset("/Game/Boti/Characters/BP_BotiCharacter.BP_BotiCharacter_C")
print(type(asset).__name__)

# List all editable properties via blueprint inspection
blueprint = asset
if hasattr(blueprint, 'get_class'):
    cls = blueprint.get_class()
    print("Parent class:", cls.get_name())

# Try to get components
if hasattr(asset, 'get_components'):
    for comp in asset.get_components():
        print("Component:", comp.get_name(), type(comp).__name__)

# Check for functions
if hasattr(asset, 'get_functions'):
    for fn in asset.get_functions():
        print("Function:", fn.get_name())

# Check for variables
if hasattr(asset, 'get_all_properties'):
    for prop in asset.get_all_properties():
        print("Property:", prop.get_name())