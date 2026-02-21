@echo off
echo [*] Downloading Pre-built InsightFace Wheel (Python 3.12)...
set WHEEL_URL=https://github.com/Gourieff/Assets/raw/refs/heads/main/Insightface/insightface-0.7.3-cp312-cp312-win_amd64.whl
set WHEEL_FILE=insightface-0.7.3-cp312-cp312-win_amd64.whl

curl.exe -L %WHEEL_URL% -o %WHEEL_FILE%

if exist %WHEEL_FILE% (
    echo [SUCCESS] Wheel downloaded. Installing...
    pip install %WHEEL_FILE%
    del %WHEEL_FILE%
    echo [DONE] InsightFace is now ready.
) else (
    echo [ERROR] Failed to download the wheel. Please check your internet connection.
)
pause
