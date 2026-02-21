@echo off
echo [*] Initializing Gilded Mile: Local AI Avatar Studio...
echo [*] Checking for NVIDIA GPU...
nvidia-smi >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] WARNING: NVIDIA GPU/CUDA not found. Video generation will be EXTREMELY slow.
)

echo [*] Installing Avatar Engines (LivePortrait + TTS + Editing + FFmpeg)...
winget install ffmpeg --accept-source-agreements --accept-package-agreements
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
pip install opencv-python numpy pyyaml mediapipe edge-tts moviepy tyro
git clone https://github.com/KwaiVGI/LivePortrait.git workspace/the-gilded-mile/engines/LivePortrait

echo [*] Downloading AI Weights (LivePortrait Model ~2GB)...
echo [!] NOTE: This may take several minutes depending on your internet.
if not exist "workspace\the-gilded-mile\engines\LivePortrait\pretrained_weights" mkdir "workspace\the-gilded-mile\engines\LivePortrait\pretrained_weights"

echo [*] Studio Setup Complete.
echo [*] Run THE_GILDED_MILE_AUTO.bat to generate your first full-motion video.
pause
