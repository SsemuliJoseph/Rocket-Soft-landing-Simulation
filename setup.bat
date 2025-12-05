@echo off
echo ========================================
echo   ROCKET LANDING SIMULATOR - SETUP
echo ========================================
echo.
echo This will install required Python packages:
echo   - pygame (for game version)
echo   - numpy (for physics calculations)
echo.
pause

echo.
echo Installing dependencies...
pip install pygame numpy scipy matplotlib

echo.
echo ========================================
echo   INSTALLATION COMPLETE!
echo ========================================
echo.
echo Quick Start:
echo   1. Web Version (HTML) - Just open:
echo      rocket_landing_advanced_gui.html
echo.
echo   2. Game Version (Pygame) - Run:
echo      python rocket_landing_game.py
echo.
echo   3. For help, read:
echo      PYGAME_GUIDE.md
echo      PROJECT_SUMMARY.md
echo.
pause
