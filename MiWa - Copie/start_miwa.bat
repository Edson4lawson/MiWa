@echo off
echo ===================================================
echo   MIWA - Lancement des Serveurs (Production/Dev)
echo ===================================================

echo 1. Verification de PM2...
where pm2 >nul 2>nul
if %errorlevel% neq 0 (
    echo PM2 n'est pas installe. Installation en cours...
    call npm install -g pm2
) else (
    echo PM2 est deja installe.
)

echo.
echo 2. Demarrage de l'ecosysteme MiWa...
call pm2 start ecosystem.config.js

echo.
echo 3. Statut des services...
call pm2 status

echo.
echo ===================================================
echo   MIWA est en ligne !
echo   Frontend: http://localhost:3000
echo   Backend:  http://localhost:8003
echo   AI Core:  http://localhost:8002
echo ===================================================
echo.
echo Appuyez sur une touche pour voir les logs en direct...
pause >nul
call pm2 logs

Allez dans 

@REM ai/
@REM  et tapez python main.py
@REM Allez dans backend/ et tapez php artisan serve
@REM Allez dans frontend/ et tapez npm run dev