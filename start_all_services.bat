@echo off
echo ========================================
echo   M I W A  -  D E M A R R A G E  A U T O M A T I Q U E
echo ========================================
echo.

:: Vérifier si Python est installé
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERREUR] Python n'est pas installé ou pas dans le PATH
    pause
    exit /b 1
)

:: Vérifier si Node.js est installé
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERREUR] Node.js n'est pas installé ou pas dans le PATH
    pause
    exit /b 1
)

echo [INFO] Verification des services en cours...

:: Tuer les processus existants pour éviter les conflits
echo [1/4] Nettoyage des processus existants...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM node.exe >nul 2>&1
timeout /t 2 >nul

:: Démarrer le serveur IA
echo [2/4] Demarrage du serveur IA (port 8005)...
start "MiWa AI Server" cmd /k "cd /d %~dp0ai && echo [AI] Demarrage du serveur... && python main_db_simple.py"

:: Attendre que l'IA soit prête
echo [INFO] Attente du demarrage de l'IA (10 secondes)...
timeout /t 10 >nul

:: Vérifier que l'IA répond
echo [INFO] Verification de l'IA...
curl -s http://localhost:8005/ >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Serveur IA actif sur http://localhost:8005
) else (
    echo [ERREUR] Le serveur IA ne repond pas
    pause
    exit /b 1
)

:: Démarrer le frontend
echo [3/4] Demarrage du frontend (port 3002)...
start "MiWa Frontend" cmd /k "cd /d %~dp0frontend && echo [FRONTEND] Installation des dependances... && npm install && echo [FRONTEND] Demarrage du serveur de developpement... && npm run dev"

:: Attendre que le frontend soit prêt
echo [INFO] Attente du demarrage du frontend (15 secondes)...
timeout /t 15 >nul

:: Vérifier que le frontend répond
echo [INFO] Verification du frontend...
curl -s http://localhost:3002/ >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Frontend actif sur http://localhost:3002
) else (
    echo [ATTENTION] Le frontend pourrait encore demarrer...
)

:: Démarrer le backend (optionnel)
echo [4/4] Demarrage du backend Laravel (port 8003)...
if exist "%~dp0backend" (
    start "MiWa Backend" cmd /k "cd /d %~dp0backend && echo [BACKEND] Demarrage de Laravel... && php artisan serve --port=8003"
) else (
    echo [INFO] Backend Laravel non trouve, passage...
)

echo.
echo ========================================
echo   M I W A  -  S E R V I C E S  A C T I F S
echo ========================================
echo.
echo [✓] Serveur IA:      http://localhost:8005
echo [✓] Frontend:       http://localhost:3002
echo [✓] Backend Laravel: http://localhost:8003 (si disponible)
echo.
echo [INFO] Application MiWa prete !
echo [INFO] Ne fermez pas cette fenetre (les services tournent en arriere-plan)
echo.
echo [UTILISATION]
echo - Allez sur: http://localhost:3002
echo - Testez l'IA: http://localhost:8005/places
echo.
pause
