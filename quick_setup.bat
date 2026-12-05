@echo off
echo Heart Treatment System - Quick Setup
echo ====================================

echo.
echo Checking Python environment...
python check_python.py

echo.
echo Setting up models...
python minimal_setup.py

echo.
echo Starting server...
python minimal_app.py

pause
