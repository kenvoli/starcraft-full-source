@echo off
title StarCraft Full Source
cd /d "%~dp0"

rem Prefer the official Windows launcher (py) so other Pythons on PATH are skipped.
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY goto :standalone

%PY% -c "import pygame, numpy" >nul 2>nul || (
    echo Installing dependencies...
    %PY% -m pip install -r requirements.txt || goto :standalone
)

set "PYTHONPATH=%~dp0src"
%PY% -m starcraft || goto :error
exit /b 0

:standalone
rem No usable Python: fall back to the prebuilt standalone build.
if exist "%~dp0StarCraft.exe" (
    start "" "%~dp0StarCraft.exe"
    exit /b 0
)
echo Python 3.10+ is required: https://www.python.org/downloads/
pause
exit /b 1

:error
echo.
echo Failed to start the game.
pause
exit /b 1
