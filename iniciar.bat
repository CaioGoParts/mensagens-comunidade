@echo off
REM Iniciar GoParts Scraper para Windows

cd /d "%~dp0"

REM Verificar se o ambiente virtual existe
if not exist "venv" (
    echo [X] Ambiente virtual nao encontrado!
    echo     Execute instalar.bat primeiro
    echo.
    pause
    exit /b 1
)

REM Ativar ambiente virtual e executar launcher
call venv\Scripts\activate.bat
python launcher.py

pause
