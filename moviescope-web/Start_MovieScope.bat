@echo off
setlocal
cd /d "%~dp0"
py -3 -c "import streamlit, pandas, plotly, sklearn" >nul 2>&1
if not errorlevel 1 goto launch
py -3 -m pip install -r requirements.txt
if errorlevel 1 goto failed
:launch
py -3 -m streamlit run app.py --server.address localhost
if errorlevel 1 goto failed
exit /b 0
:failed
echo MovieScope could not start. Check that Python is installed and read the error above.
pause
exit /b 1
