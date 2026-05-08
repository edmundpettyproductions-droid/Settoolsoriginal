@echo off
cd /d "%~dp0"
echo.
echo  ==========================================
echo    SET TOOLS  --  starting local server
echo  ==========================================
echo.

if not exist .env (
    echo  [!] No .env file found.
    echo      Copy .env.example to .env and add your ANTHROPIC_API_KEY.
    echo.
)

echo  Installing / verifying dependencies...
pip install -r requirements.txt --quiet

echo.
echo  Server starting at http://localhost:5000
echo  Opening browser in 2 seconds...
echo.

start /b "" timeout /t 2 /nobreak >nul && start http://localhost:5000
python app.py

pause
