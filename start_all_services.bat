@echo off
setlocal enabledelayedexpansion

:: Debug: Afficher le démarrage
echo ========================================
echo   DEBUG : Demarrage du script MiWa...
echo ========================================
pause

:: Configuration des ports
set AI_PORT=8005
set FRONT_PORT=3002
set BACK_PORT=8003

echo [1/4] NETTOYAGE DES PROCESSUS EXISTANTS...
echo.

:: Tuer les processus sur les ports specifiques
for %%p in (%AI_PORT% %FRONT_PORT% %BACK_PORT%) do (
    echo [+] Verfication du port %%p...
    for /f "tokens=5" %%a in ('netstat -aon ^| findstr :%%p ^| findstr LISTENING') do (
        if not "%%a"=="" (
            echo [+] Libération du port %%p (PID: %%a)...
            taskkill /F /PID %%a >nul 2>&1
        )
    )
)

echo.
echo [2/4] DEMARRAGE DU SERVEUR IA (FastAPI)...
echo.

cd /d "%~dp0ai"
if errorlevel 1 (
    echo [ERREUR] Impossible de trouver le dossier 'ai'
    pause
    exit /b 1
)

:: Installation/Verification des dependances Python
echo [INFO] Verification des dependances Python...
..\.venv\Scripts\pip.exe install -r requirements.txt >nul 2>&1

start "MiWa AI Server" cmd /k "cd /d %~dp0ai && echo [AI] Lancement sur le port %AI_PORT%... && ..\.venv\Scripts\python.exe main_db_simple.py"

:: Attente du demarrage de l'IA
echo [INFO] Attente du demarrage (5s)...
timeout /t 5 >nul

echo.
echo [3/4] DEMARRAGE DU FRONTEND (Vite)...
echo.

cd /d "%~dp0frontend"
if errorlevel 1 (
    echo [ERREUR] Impossible de trouver le dossier 'frontend'
    pause
    exit /b 1
)

start "MiWa Frontend" cmd /k "cd /d %~dp0frontend && echo [FRONTEND] Lancement sur le port %FRONT_PORT%... && npm run dev -- --port %FRONT_PORT%"

echo.
echo [4/4] DEMARRAGE DU BACKEND LARAVEL...
echo.

if exist "%~dp0backend" (
    cd /d "%~dp0backend"
    start "MiWa Backend" cmd /k "cd /d %~dp0backend && echo [BACKEND] Lancement de Laravel sur le port %BACK_PORT%... && php artisan serve --port=%BACK_PORT%"
    echo [OK] Commande envoyée pour Laravel.
) else (
    echo [INFO] Dossier backend non trouve, passage de cette etape.
)

echo.
echo ========================================
echo   SERVICES LANCES AVEC SUCCES !
echo ========================================
echo.
echo  - Frontend: http://localhost:%FRONT_PORT%
echo  - API IA:   http://localhost:%AI_PORT%
echo  - Backend:  http://localhost:%BACK_PORT%
echo.
echo [INFO] Ne fermez pas les nouvelles fenetres de terminal.
echo [INFO] Fin du script.
pause
