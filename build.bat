@echo off
chcp 65001
echo ============================================
echo  AdwaitaLINESeed Font Builder
echo ============================================

echo.
echo [1/4] Merging fonts with FontForge...
"C:\Program Files\FontForgeBuilds\bin\ffpython.exe" marge_regular.py
if %errorlevel% neq 0 (
    echo ERROR: merge_font.py failed.
    pause
    exit /b 1
)

echo.
echo [2/4] Fixing metrics with fonttools...
.venv\Scripts\python.exe marge_regular_fix.py
if %errorlevel% neq 0 (
    echo ERROR: fix_metrics.py failed.
    pause
    exit /b 1
)

echo.
echo [3/4] Merging fonts with FontForge...
"C:\Program Files\FontForgeBuilds\bin\ffpython.exe" marge_bold.py
if %errorlevel% neq 0 (
    echo ERROR: merge_font.py failed.
    pause
    exit /b 1
)

echo.
echo [4/4] Fixing metrics with fonttools...
.venv\Scripts\python.exe marge_bold_fix.py
if %errorlevel% neq 0 (
    echo ERROR: fix_metrics.py failed.
    pause
    exit /b 1
)

echo.
echo ============================================
echo  Done
echo ============================================
pause
