@echo off
echo Starting Cloud Architecture Assessment Tool...
echo.

echo Starting Backend Server...
start "Backend" cmd /k "cd backend && python -m uvicorn main:app --port 8000 --host 127.0.0.1"

echo Waiting 3 seconds...
timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start "Frontend" cmd /k "cd frontend && npm start"

echo.
echo ✅ Both servers are starting!
echo ✅ Backend: http://localhost:8000
echo ✅ Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause >nul 