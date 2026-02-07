@echo off
echo ==========================================
echo    Job Search Assistant Flask App
echo ==========================================
echo.
echo Starting Flask Web Application...
echo.
echo The application will be available at:
echo   - Dashboard: http://localhost:5000/
echo   - Job Search: http://localhost:5000/job_search
echo   - Resume Analysis: http://localhost:5000/resume_analysis
echo   - Interview Prep: http://localhost:5000/interview_prep
echo   - Career Chat: http://localhost:5000/career_chat
echo   - Saved Jobs: http://localhost:5000/saved_jobs
echo.
echo Press Ctrl+C to stop the application
echo ==========================================
echo.

cd /d "%~dp0"

REM Check if virtual environment exists
if exist venv (
    echo Activating virtual environment...
    call venv\Scripts\activate
) else (
    echo No virtual environment found, using system Python...
)

REM Install requirements if they don't exist
if exist requirements.txt (
    echo Installing/updating requirements...
    pip install -r requirements.txt
)

REM Run the Flask application
python run.py

pause
