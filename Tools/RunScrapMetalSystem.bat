@echo off
REM ============================================================================
REM  RunScrapMetalSystem.bat
REM  Ejecuta CreateScrapMetalSystem.py dentro del Unreal Editor (UE 5.7)
REM
REM  Uso: Ejecutar este .bat directamente desde el Editor de Unreal
REM       (Window > Developer Tools > Python Editor)
REM       o via commandlet:
REM
REM   UnrealEditor.exe "c:\Users\Said-\Documents\Unreal Projects\Boti\Boti.uproject"
REM        -run python "c:\Users\Said-\Documents\Unreal Projects\Boti\Tools\CreateScrapMetalSystem.py"
REM
REM ============================================================================
set UE_PATH=C:\Program Files\Epic Games\UE_5.7\Engine\Binaries\Win64\UnrealEditor.exe
set PROJECT=c:\Users\Said-\Documents\Unreal Projects\Boti\Boti.uproject
set SCRIPT=%~dp0CreateScrapMetalSystem.py

echo Running ScrapMetal System setup in Unreal Editor...
echo Project: %PROJECT%
echo Script:  %SCRIPT%
echo.

"%UE_PATH%" "%PROJECT%" -run python "%SCRIPT%"

echo.
echo Done. If actors were placed, check the map M_Boti_Industrial_Arena.
echo If errors about Blueprint not found, run CreateBotiIndustrialArena.py first.
pause