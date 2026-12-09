@echo off
title Actualizar Little Maestro en la web
cd /d "%~dp0"

echo Copiando la ultima version de la app...
copy /Y "..\Little Maestro App FINAL.html" "index.html" >nul
if errorlevel 1 (
  echo.
  echo No encuentro "Little Maestro App FINAL.html" en la carpeta de arriba.
  pause
  exit /b 1
)

copy /Y "..\sw.js" "sw.js" >nul
copy /Y "..\assets\repertoire.js" "assets\repertoire.js" >nul
xcopy /Y /Q "..\midi\*" "midi\" >nul
xcopy /Y /Q "..\assets\icon-*.png" "assets\" >nul

echo Subiendo a GitHub...
git add -A
git commit -m "Actualizar la app" >nul 2>&1
if errorlevel 1 echo (no habia cambios que subir)
git push

echo.
echo Listo. En unos 30 segundos la web estara actualizada.
echo La app instalada se actualiza sola la proxima vez que la abras.
echo.
pause
