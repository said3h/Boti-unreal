@echo off
REM Generate Visual Studio project files for Boti C++ module
REM Then build the project

set UE_ROOT=C:\Program Files\Epic Games\UE_5.7
set PROJECT=c:\Users\Said~\Documents\Unreal Projects\Boti\Boti.uproject

echo Generating Visual Studio project files...
"%UE_ROOT%\Engine\Binaries\DotNET\AutomationTool\UnrealBuildTool.exe" -ProjectFiles -Project="%PROJECT%" -Game -Engine -NoEnginePlugins -ExternalFilesDir="%PROJECT%:..\Intermediate" 2>&1

echo.
echo If generation succeeded, open Boti.sln and build.
echo If you get access denied on Engine directory, copy the generated files from Intermediate folder.
pause