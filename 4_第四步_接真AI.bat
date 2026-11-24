@echo off
title Python Peilian - Step 4 - needs API key
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" goto missing

if "%DEEPSEEK_API_KEY%"=="" goto nokey

REM ---------------------------------------------------------------
REM  If port 8501 is already listening, assume the app is running.
REM ---------------------------------------------------------------
netstat -an -p TCP | findstr /c:"LISTENING" | findstr /c:":8501 " >nul 2>&1
if not errorlevel 1 goto already

echo.
echo   Starting step 4 ...
echo.
echo   ============================================================
echo    KEEP THIS BLACK WINDOW OPEN. It is the engine.
echo    Close it or press Ctrl+C to stop the app.
echo   ============================================================
echo.
echo   Your browser will open by itself in about 10 seconds.
echo   If it does NOT open, use your browser and type:  localhost:8501
echo.

REM ---------------------------------------------------------------
REM  Open the browser ourselves, ~10s later, in a minimised helper.
REM  Why not let streamlit do it?  On Windows streamlit calls
REM  Python's webbrowser, which on some PCs reports success but
REM  never opens anything.  cmd's "start" is the reliable way.
REM ---------------------------------------------------------------
start "" /min cmd /c "timeout /t 10 /nobreak >nul & start http://localhost:8501"

".venv\Scripts\python.exe" -m streamlit run step4_ai.py --browser.gatherUsageStats false

echo.
echo   App stopped. Press any key to close this window.
pause >nul
exit /b 0

:already
echo.
echo   ============================================================
echo    [NOTICE] Port 8501 is already in use.
echo.
echo    The app looks like it is ALREADY RUNNING.
echo    (an old black window is probably still open somewhere)
echo.
echo    Opening your browser to the running app now.
echo.
echo    If that page does not work: close the OLD black window,
echo    then double-click this file again.
echo   ============================================================
echo.
timeout /t 3 /nobreak >nul
start http://localhost:8501
exit /b 0

:missing
echo.
echo   [ERROR] Cannot find .venv folder.
echo   This file must stay inside the my-first-app folder.
echo   Do not move it out by itself.
echo.
pause
exit /b 1
