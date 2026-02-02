@echo off

echo  Secure Intel Realtime – Automated Pipeline


REM Go to project directory
cd /d %~dp0

REM Create virtual environment if missing
if not exist venv (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate

REM Install dependencies
echo [INFO] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

REM Train ML model
echo [INFO] Training ML model...
python ml\train_xgb.py

REM Start scheduler in new window
echo [INFO] Starting automated scans...
start cmd /k python automation\scheduler.py

REM Launch dashboard
echo [INFO] Launching dashboard...
streamlit run dashboard\app.py
