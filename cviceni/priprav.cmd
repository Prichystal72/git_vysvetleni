@echo off
rem Cvicna repa ke kurzu. Nic existujiciho nemaze ani nemeni.
setlocal
if "%~1"=="" (echo Pouziti: priprav.cmd cislo_kapitoly & pause & exit /b 1)
where git >nul 2>nul || (echo Chybi git. & pause & exit /b 1)
findstr /x /c:":kap%~1" "%~f0" >nul || (echo Neznama kapitola %~1 & pause & exit /b 1)
set "KDE=%USERPROFILE%\git_cviceni\kap%~1"
set N=1
:hledej
if exist "%KDE%_%N%" (set /a N+=1 & goto hledej)
set "KDE=%KDE%_%N%"
mkdir "%KDE%" || (echo Nelze vytvorit %KDE% & pause & exit /b 1)
cd /d "%KDE%"
set GIT_AUTHOR_NAME=Ucastnik
set GIT_AUTHOR_EMAIL=ucastnik@kurz.local
set GIT_COMMITTER_NAME=Ucastnik
set GIT_COMMITTER_EMAIL=ucastnik@kurz.local
call :kap%~1
echo.
echo Cvicne repo je pripravene: %CD%
if /i "%~2"=="test" (endlocal & cd /d "%KDE%" & exit /b 0)
cmd /k
exit /b 0

:repo
rem %1 = slozka
git init -q -b main %1
git -C %1 config core.autocrlf false
git -C %1 config user.name Ucastnik
git -C %1 config user.email ucastnik@kurz.local
exit /b 0

:kap1
call :repo pc
exit /b 0

:kap2
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
git init -q --bare -b main hrad.git
git -C pc remote add origin ../hrad.git
git -C pc push -q -u origin main
git clone -q hrad.git franta
git -C franta config core.autocrlf false
>franta\linka.txt echo dopravnik = 350
git -C franta commit -qam "Franta: dopravnik 350"
git -C franta push -q
exit /b 0

:kap3
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
git -C pc switch -q -c rychle
>pc\linka.txt echo dopravnik = 500
git -C pc commit -qam "Rychle"
git -C pc switch -q main
>pc\linka.txt echo dopravnik = 200
git -C pc commit -qam "Opatrne"
exit /b 0

:kap4
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
exit /b 0

:kap5
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
>pc\linka.txt echo dopravnik = 350
git -C pc commit -qam "Rychlejsi dopravnik"
exit /b 0

:kap6
call :repo pc
>pc\linka.txt echo verze 1
git -C pc add -A
git -C pc commit -qm "Verze 1"
>>pc\linka.txt echo verze 2
git -C pc commit -qam "Verze 2"
>>pc\linka.txt echo verze 3
git -C pc commit -qam "Verze 3"
>>pc\linka.txt echo CHYBA
git -C pc commit -qam "Verze 4"
>>pc\linka.txt echo verze 5
git -C pc commit -qam "Verze 5"
>>pc\linka.txt echo verze 6
git -C pc commit -qam "Verze 6"
exit /b 0

:kap7
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
exit /b 0

:kap8
call :repo pc
>pc\tmp.log echo log
git -C pc add -A
git -C pc commit -qm "S logem"
>pc\.gitignore echo *.log
git -C pc add .gitignore
git -C pc commit -qm "Ignore"
exit /b 0

:kap9
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
exit /b 0

:kap10
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
git init -q --bare -b main hrad.git
git -C pc remote add origin ../hrad.git
git -C pc push -q -u origin main
git clone -q hrad.git franta
>franta\navod.txt echo zapni vypinac
git -C franta add -A
git -C franta commit -qm "Prace: navod"
git -C franta push -q
>pc\linka.txt echo dopravnik = 360
git -C pc commit -qam "Doma: dopravnik"
exit /b 0

:kap11
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
git -C pc switch -q -c navod
>pc\navod.txt echo navod
git -C pc add -A
git -C pc commit -qm "Navod"
git -C pc switch -q main
>pc\linka.txt echo dopravnik = 350
git -C pc commit -qam "Rychleji"
git -C pc switch -q navod
exit /b 0

:kap12
call :repo pc
>pc\linka.txt echo dopravnik = 300
git -C pc add -A
git -C pc commit -qm "Prvni verze"
git -C pc switch -q -c oprava
>pc\linka.txt echo dopravnik = 320
git -C pc commit -qam "Oprava"
git -C pc switch -q main
exit /b 0

:kap13
set GIT_AUTHOR_NAME=
set GIT_AUTHOR_EMAIL=
set GIT_COMMITTER_NAME=
set GIT_COMMITTER_EMAIL=
exit /b 0
