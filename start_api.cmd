@echo off
setlocal

cd /d "%~dp0"

set "PYTHON_EXE=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if not exist "%PYTHON_EXE%" (
  set "PYTHON_EXE=python"
)

if not exist "%PYTHON_EXE%" if not "%PYTHON_EXE%"=="python" (
  echo Python was not found. Install Python or run this from Codex with workspace dependencies installed.
  exit /b 1
)

echo Starting API service at http://127.0.0.1:5000
"%PYTHON_EXE%" api_service.py
