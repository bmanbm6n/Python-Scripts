@echo off
setlocal
title Choix de l'emplacement de sauvegarde iPhone

rem ===== A adapter si besoin =====
set "INTERNE=D:\iOS_Backup"
set "NOM_EXTERNE=SAVED"
set "DOSSIER_EXTERNE=iOS_Backup_Win"
rem ===============================

set "LIEN1=%USERPROFILE%\Apple\MobileSync\Backup"
set "LIEN2=%APPDATA%\Apple Computer\MobileSync\Backup"

call :app_ouverte
if "%OUVERTE%"=="1" goto :ouvert

echo.
echo  Ou voulez-vous sauvegarder l'iPhone ?
echo.
echo    1 - Disque interne Backup_Win  : %INTERNE%  (emplacement par defaut)
echo    2 - Disque externe %NOM_EXTERNE%  : une seule sauvegarde, puis retour a Backup_Win
echo.
choice /C 12 /N /M "Votre choix 1 ou 2 : "
if errorlevel 2 goto :externe
set "CIBLE=%INTERNE%"
call :appliquer || goto :fin
echo.
echo  Vous pouvez maintenant ouvrir Appareils Apple et lancer la sauvegarde.
goto :fin

:externe
rem Cherche le disque dont le nom de volume est SAVED, quelle que soit sa lettre
set "LETTRE="
for %%L in (D E F G H I J K L M N O P Q R S T U V W X Y Z) do (
  vol %%L: 2>nul | find /I " %NOM_EXTERNE%" >nul && if not defined LETTRE set "LETTRE=%%L"
)
if not defined LETTRE (
  echo.
  echo  [ERREUR] Le disque %NOM_EXTERNE% n'est pas branche. Rien n'a ete modifie.
  goto :fin
)
set "CIBLE=%LETTRE%:\%DOSSIER_EXTERNE%"
echo.
echo  Disque %NOM_EXTERNE% trouve en %LETTRE%:
call :appliquer || goto :fin

echo.
echo  ----------------------------------------------------------------
echo   1. Ouvrez Appareils Apple et lancez la sauvegarde.
echo   2. Quand elle est terminee, FERMEZ Appareils Apple.
echo   Le lien reviendra alors automatiquement sur Backup_Win.
echo   NE FERMEZ PAS cette fenetre avant.
echo  ----------------------------------------------------------------
echo.
echo  En attente de l'ouverture d'Appareils Apple...

:attente_ouverture
call :app_ouverte
if "%OUVERTE%"=="1" goto :attente_fermeture
timeout /t 3 /nobreak >nul
goto :attente_ouverture

:attente_fermeture
echo  Appareils Apple est ouvert. En attente de sa fermeture...
:boucle_fermeture
timeout /t 5 /nobreak >nul
call :app_ouverte
if "%OUVERTE%"=="1" goto :boucle_fermeture

echo.
echo  Appareils Apple ferme : retour a Backup_Win.
set "CIBLE=%INTERNE%"
call :appliquer
echo.
echo  Termine. Cette fenetre se fermera dans 10 secondes.
timeout /t 10 >nul
endlocal
exit /b

rem ---------- Sous-programmes ----------

:appliquer
for %%D in ("%CIBLE%") do set "LECTEUR=%%~dD"
if not exist "%LECTEUR%\" (
  echo.
  echo  [ERREUR] Le disque %LECTEUR% n'est pas branche. Rien n'a ete modifie.
  exit /b 1
)
if not exist "%CIBLE%" mkdir "%CIBLE%"
echo.
call :relier "%LIEN1%"
call :relier "%LIEN2%"
exit /b 0

:relier
rem Ignore l'emplacement si le dossier MobileSync n'existe pas
if not exist "%~dp1" exit /b
rem rmdir supprime seulement le lien, ou un dossier VIDE ; jamais de donnees
rmdir "%~1" 2>nul
mklink /J "%~1" "%CIBLE%" >nul 2>&1
if errorlevel 1 (
  echo  [!] Impossible de modifier : %~1
  echo      C'est sans doute un vrai dossier non vide : il n'a pas ete touche.
) else (
  echo  [OK] %~1
  echo       pointe maintenant vers %CIBLE%
)
exit /b

:app_ouverte
set "OUVERTE=0"
tasklist /FI "IMAGENAME eq AppleDevices.exe" 2>nul | find /I "AppleDevices.exe" >nul && set "OUVERTE=1"
tasklist /FI "IMAGENAME eq iTunes.exe" 2>nul | find /I "iTunes.exe" >nul && set "OUVERTE=1"
exit /b

:ouvert
echo.
echo  Fermez d'abord Appareils Apple / iTunes, puis relancez ce script.
goto :fin

:fin
echo.
pause
endlocal
