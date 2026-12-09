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
git -c safe.directory="%CD%" add -A
if errorlevel 1 goto fallo
git -c safe.directory="%CD%" diff --cached --quiet
if errorlevel 2 goto fallo
if errorlevel 1 (
  git -c safe.directory="%CD%" commit -m "Actualizar la app"
  if errorlevel 1 goto fallo
) else (
  echo (no habia cambios nuevos que guardar)
)
git -c safe.directory="%CD%" push
if errorlevel 1 goto fallo

echo.
echo Listo. En unos 30 segundos la web estara actualizada.
echo La app instalada se actualiza sola la proxima vez que la abras.
echo.
pause
exit /b 0

:fallo
echo.
echo No se pudo publicar en GitHub. Los cambios siguen guardados en esta carpeta.
echo Revisa el error que aparece arriba antes de volver a intentarlo.
pause
exit /b 1
