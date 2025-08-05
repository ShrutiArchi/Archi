@echo off
echo ===================================================
echo AWS Architecture Performance Assessment Tool Setup
echo ===================================================
echo.

echo Step 1: Installing Python dependencies...
cd backend
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
cd ..

echo.
echo Step 2: Installing Node.js dependencies...
cd frontend
call npm install
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Node.js dependencies
    pause
    exit /b 1
)
cd ..

echo.
echo ===================================================
echo Setup completed successfully!
echo ===================================================
echo.
echo To start the application, run: start.bat
echo.
echo Manual start commands:
echo Backend:  cd backend && uvicorn main:app --reload --port 8000
echo Frontend: cd frontend && npm start
echo.
pause 