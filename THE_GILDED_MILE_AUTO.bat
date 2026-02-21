@echo off
setlocal enabledelayedexpansion

echo ==================================================
echo   THE GILDED MILE : FULL AUTO-PILOUT v1.0
echo ==================================================

echo [*] STEP 1: Researching latest Credit Card Trends...
python workspace\the-gilded-mile\showrunner_automation.py

echo [*] STEP 2: Synthesizing 'High-Class' Script into Video...
python workspace\the-gilded-mile\gilded_master_generator.py

echo [*] STEP 3: Preparing Final Export...
echo [SUCCESS] Your 'Gilded' Video is ready in: workspace\the-gilded-mile\output\

pause
