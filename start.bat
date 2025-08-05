@echo off
echo Starting AWS Architecture Performance Assessment Tool...
echo.

echo Starting Backend (FastAPI)...
start cmd /k "cd backend && python -m uvicorn main:app --reload --port 8000"

timeout /t 3

echo Starting Frontend (React)...
start cmd /k "cd frontend && npm start"

echo.
echo Both services are starting...
echo Backend will be available at: http://localhost:8000
echo Frontend will be available at: http://localhost:3000
echo.
pause 