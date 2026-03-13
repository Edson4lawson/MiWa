@echo off
echo ===================================================
echo   MIWA - Arret des Serveurs
echo ===================================================

echo Arret de tous les processus PM2...
call pm2 stop all
call pm2 delete all

echo.
echo ===================================================
echo   MIWA est arrete.
echo ===================================================
echo.
pause
