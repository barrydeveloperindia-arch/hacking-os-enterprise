@echo off
echo [*] Initializing Vision Cortex Host Setup...
pip install opencv-python ultralytics requests mss pygetwindow pywin32
echo [!] Setup Complete. You can now run: python scripts/host_sentinel.py
pause
