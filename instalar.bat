@echo off
REM Instalador GoParts Scraper para Windows

echo =============================================
echo   INSTALADOR GOPARTS SCRAPER (Windows)
echo =============================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] Python nao encontrado!
    echo     Por favor, instale Python 3.7 ou superior de:
    echo     https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado
python --version
echo.

REM Verificar Chrome
where chrome >nul 2>&1
if errorlevel 1 (
    echo [!] Chrome nao encontrado!
    echo     O scraper precisa do Google Chrome instalado.
    echo     Baixe de: https://www.google.com/chrome/
    echo.
    echo     Pressione qualquer tecla para continuar mesmo assim...
    pause
)

echo.
echo [*] Criando ambiente virtual...
python -m venv venv

echo [*] Instalando dependencias...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller

echo.
echo [*] Gerando executavel GoParts-Comunidade.exe ...
pyinstaller build_windows.spec --clean --noconfirm
echo.

if exist "dist\GoParts-Comunidade.exe" (
    echo =============================================
    echo [OK] EXECUTAVEL GERADO COM SUCESSO!
    echo =============================================
    echo.
    echo Arquivo: dist\GoParts-Comunidade.exe
    echo Copie o .exe para qualquer pasta e execute!
) else (
    echo =============================================
    echo [OK] INSTALACAO CONCLUIDA ^(sem .exe^)
    echo =============================================
    echo Para usar o scraper:
    echo   Execute: iniciar.bat
)
echo.
pause
