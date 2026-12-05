@echo off
echo Heart Treatment System Setup
echo ============================

echo.
echo Step 1: Installing Python dependencies...
python install_dependencies.py

echo.
echo Step 2: Setting up models...
python simple_setup.py

echo.
echo Step 3: Starting the API server...
echo You can now run: python simple_app.py
echo.
pause
