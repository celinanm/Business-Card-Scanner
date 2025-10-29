@echo off
echo ========================================
echo Business Card Scanner - Setup Helper
echo ========================================
echo.

echo [1/3] Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python first.
    pause
    exit /b 1
)
echo ✅ Python found!
echo.

echo [2/3] Installing Python packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install packages!
    pause
    exit /b 1
)
echo ✅ Packages installed!
echo.

echo [3/3] Checking Tesseract...
where tesseract
if errorlevel 1 (
    echo ⚠️  Tesseract OCR not found in PATH
    echo Please install from: https://github.com/UB-Mannheim/tesseract/wiki
    echo.
    echo After installing, make sure it's at:
    echo C:\Program Files\Tesseract-OCR\tesseract.exe
    echo.
) else (
    echo ✅ Tesseract found!
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Put business card images in the Picture\ folder
echo 2. Run: python auto_scan_folder.py
echo 3. Check business_cards.xlsx for results!
echo.
echo Test it now:
echo   python create_sample_card.py
echo   python auto_scan_folder.py
echo.
pause
