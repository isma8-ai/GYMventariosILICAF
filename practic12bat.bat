practic12bat

@echo off
title Menu De Paginas Web


:Menu
cls
echo MENU DE OPCIONES
echo 1. Abrir Google
echo 2. Abrir Youtube
echo 3. Abrir Github
echo 4. Abrir Wikipedia
echo 5. Salir

set /p opcion=Selecciona una opcion:

if %opcion%==1 goto Google
if %opcion%==2 goto Youtube
if %opcion%==3 goto Github
if %opcion%==4 goto Wikipedia
if %opcion%==5 goto Salir

echo opcion Invalida...
pause
goto Menu

:Google
echo Abriendo Google...
start https://www.Google.com
goto regresar

:Youtube
echo Abriendo Youtube...
start https://www.Youtube.com
goto regresar

:Github
echo Abriendo Github...
start https://www.Github.com
goto regresar

:Wikipedia
echo Abriendo Wikipedia...
start https://www.Wikipedia.com
goto regresar

:regresar
echo.
pause
goto Menu

:Salir
echo Saliendo del programa...
exit
