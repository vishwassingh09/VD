@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "INPUT_PDF=%~1"

if "%INPUT_PDF%"=="" (
    for /f "usebackq delims=" %%F in (`powershell -NoProfile -Command "Add-Type -AssemblyName System.Windows.Forms; $f = New-Object System.Windows.Forms.OpenFileDialog; $f.InitialDirectory = 'D:\VD\1.Vishwa Darpan Files\3.PDF'; $f.Filter = 'PDF files (*.pdf)|*.pdf'; if ($f.ShowDialog() -eq 'OK') { $f.FileName }"`) do set "INPUT_PDF=%%F"
)

if "%INPUT_PDF%"=="" (
    echo No PDF selected. Exiting.
    pause
    exit /b 1
)

for %%I in ("%INPUT_PDF%") do set "OUT_PDF=%%~dpnI_BW_PRINT.pdf"

echo Converting: "%INPUT_PDF%"
echo Output:     "%OUT_PDF%"
python "%SCRIPT_DIR%convert_to_bw_print.py" "%INPUT_PDF%" "%OUT_PDF%"

if errorlevel 1 (
    echo.
    echo Conversion failed.
    pause
    exit /b 1
)

echo.
echo Done! B^&W Print PDF is ready: "%OUT_PDF%"
pause
