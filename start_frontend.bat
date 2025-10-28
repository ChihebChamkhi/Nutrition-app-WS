@echo off
echo Starting Frontend Server...
echo.

cd frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

REM Start the React app
echo Starting React app on http://localhost:3000
echo.
call npm start

pause

