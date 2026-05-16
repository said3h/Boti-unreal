using UnrealBuildTool;
using System.Collections.Generic;

public class BotiEditorTarget : TargetRules
{
	public BotiEditorTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Editor;
		DefaultBuildSettings = BuildSettingsVersion.V6;
		IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
		ExtraModuleNames.Add("Boti");
	}
}
