@echo off
echo Starting Backend Server...
echo.

cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install dependencies if needed
echo Checking dependencies...
pip install -r requirements.txt --quiet

REM Start the server
echo Starting FastAPI server on http://localhost:8000
echo.
python -m uvicorn main:app --reload

pause

