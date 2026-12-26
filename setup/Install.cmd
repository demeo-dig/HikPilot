@echo off
setlocal
pushd "%~dp0"
py -3 -V >nul 2>&1
if not errorlevel 1 (
    py -3 setup_tv.py
) else (
    python -V >nul 2>&1
    if errorlevel 1 (
        echo Install Python 3 first. See START-HERE.txt. / Zainstaluj Python 3. Zobacz START-HERE.txt.
    ) else (
        python setup_tv.py
    )
)
popd
echo Press any key to close. / Nacisnij klawisz, aby zamknac.
pause >nul
