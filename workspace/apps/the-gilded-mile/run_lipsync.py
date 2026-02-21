"""
Gilded Mile: Audio-Driven Lip Sync Pipeline
Step 1: Create a static face video from avatar image
Step 2: Run Wav2Lip to sync lips to narration audio
"""

import os
import sys
import subprocess
import cv2
import numpy as np
from PIL import Image

BASE_PATH = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile"
AVATAR_IMAGE = os.path.join(BASE_PATH, "assets", "avataar.png")
WAV2LIP_DIR = os.path.join(BASE_PATH, "engines", "Wav2Lip")
OUTPUT_DIR = os.path.join(BASE_PATH, "output")

AUDIO_FILE = os.path.join(OUTPUT_DIR, "Infinia_Part1_narration.mp3")
FACE_VIDEO = os.path.join(OUTPUT_DIR, "avatar_face_video.mp4")
FINAL_OUTPUT = os.path.join(OUTPUT_DIR, "GILDED_LIPSYNC_Part1.mp4")

def create_face_video(image_path, audio_path, output_video, fps=25):
    """Create a static video from the avatar image, matching audio duration."""
    print("[*] Step 1: Creating static face video from avatar...")
    
    # Get audio duration using MoviePy
    from moviepy import AudioFileClip
    with AudioFileClip(audio_path) as a:
        duration = a.duration
    print(f"[+] Audio duration: {duration:.2f}s")
    
    # Load and resize image to face-forward format (Wav2Lip works best with 720p-ish)
    img = cv2.imread(image_path)
    if img is None:
        # Try with PIL
        pil_img = Image.open(image_path)
        img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    
    h, w = img.shape[:2]
    # Pad to maintain aspect while making it at least 480 high
    target_h = max(480, h)
    target_w = int(w * target_h / h)
    if target_w % 2 != 0: target_w += 1
    if target_h % 2 != 0: target_h += 1
    img = cv2.resize(img, (target_w, target_h))
    
    print(f"[+] Frame size: {target_w}x{target_h}")
    
    # Write video frames
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video + ".tmp.mp4", fourcc, fps, (target_w, target_h))
    
    total_frames = int(duration * fps) + 1
    for i in range(total_frames):
        out.write(img)
    out.release()
    
    # Use ffmpeg to combine with a proper container
    subprocess.run([
        "ffmpeg", "-y",
        "-i", output_video + ".tmp.mp4",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        output_video
    ], check=True)
    
    os.remove(output_video + ".tmp.mp4")
    print(f"[+] Face video ready: {output_video}")


def run_wav2lip(face_video, audio_file, output_file):
    """Run Wav2Lip inference."""
    print("\n[*] Step 2: Running Wav2Lip lip sync...")
    
    checkpoint = os.path.join(WAV2LIP_DIR, "checkpoints", "wav2lip_gan.pth")
    script = os.path.join(WAV2LIP_DIR, "inference.py")
    
    cmd = [
        sys.executable, script,
        "--checkpoint_path", checkpoint,
        "--face", face_video,
        "--audio", audio_file,
        "--outfile", output_file,
        "--resize_factor", "1",
        "--pads", "0", "15", "0", "0",  # pad top for better chin coverage
        "--wav2lip_batch_size", "128",
        "--face_det_batch_size", "16",
        "--nosmooth",  # sharper lips
    ]
    
    print(f"[*] Command: {' '.join(cmd)}")
    subprocess.run(cmd, cwd=WAV2LIP_DIR, check=True)
    print(f"\n[+] LIP SYNC COMPLETE: {output_file}")


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print("=" * 60)
    print("  THE GILDED MILE: LIP SYNC ENGINE")
    print("=" * 60)
    
    # Step 1: Create face video
    create_face_video(AVATAR_IMAGE, AUDIO_FILE, FACE_VIDEO)
    
    # Step 2: Run Wav2Lip
    run_wav2lip(FACE_VIDEO, AUDIO_FILE, FINAL_OUTPUT)
    
    print(f"\n=== MISSION ACCOMPLISHED ===")
    print(f"Lip-synced video: {FINAL_OUTPUT}")
