@echo off
setlocal

set REPOS=clawd-milo clawd-bobby clawd-wendy clawd-dwight clawd-anders clawd-dax clawd-remy clawd-tony milo-hq dbtech-os dbtech45

set TEMP_DIR=C:\Users\derek\clawd\temp-mirrors

if not exist "%TEMP_DIR%" mkdir "%TEMP_DIR%"

for %%R in (%REPOS%) do (
    echo.
    echo ========================================
    echo Mirroring %%R
    echo ========================================
    
    REM Create repo on Milobuilds45 if it doesn't exist
    gh repo create Milobuilds45/%%R --private --confirm 2>nul
    
    REM Clone bare from 7LayerLabs
    if exist "%TEMP_DIR%\%%R.git" rd /s /q "%TEMP_DIR%\%%R.git"
    git clone --bare https://github.com/7LayerLabs/%%R.git "%TEMP_DIR%\%%R.git"
    
    REM Push mirror to Milobuilds45
    cd /d "%TEMP_DIR%\%%R.git"
    git push --mirror https://github.com/Milobuilds45/%%R.git
    
    echo %%R DONE
)

echo.
echo ========================================
echo ALL REPOS MIRRORED
echo ========================================

rd /s /q "%TEMP_DIR%"
