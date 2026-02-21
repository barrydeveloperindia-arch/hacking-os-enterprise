"""
THE GILDED MILE | Full Lip-Sync Pipeline
Stage 1: LivePortrait → Natural head/body animation (loop driving video to fill audio length)
Stage 2: Wav2Lip → Precise lip sync from audio on top of the animated video
Result: Natural-looking talking avatar perfectly synced to narration
"""

import os, sys, subprocess, cv2, numpy as np
from pathlib import Path

BASE = Path(r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile")
LP_DIR = BASE / "engines" / "LivePortrait"
W2L_DIR = BASE / "engines" / "Wav2Lip"
OUTPUT = BASE / "output"
ASSETS = BASE / "assets"

AVATAR = str(ASSETS / "avataar.png")
DRIVING = str(LP_DIR / "assets" / "examples" / "driving" / "d0.mp4")
AUDIO_WAV = str(OUTPUT / "Infinia_Part1_narration.wav")
AUDIO_MP3 = str(OUTPUT / "Infinia_Part1_narration.mp3")

STAGE1_OUT_DIR = str(OUTPUT / "lp_animated")  # LivePortrait writes here
STAGE2_IN = str(OUTPUT / "lp_looped.mp4")     # Looped LivePortrait output
FINAL_OUT = str(OUTPUT / "GILDED_FINAL_Part1.mp4")

AUDIO_DURATION = 18.69  # seconds

# ─────────────────────────────────────────────────────────
# STEP 1: Run LivePortrait on the FULL audio duration
# We loop the driving video to match via flag_crop_driving_video=False
# LivePortrait will loop source automatically to match driving length
# ─────────────────────────────────────────────────────────

def loop_driving_video(input_video, output_video, target_duration):
    """Loop the driving video to match target audio duration."""
    cap = cv2.VideoCapture(input_video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    all_frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        all_frames.append(frame)
    cap.release()
    
    target_frames = int(target_duration * fps) + 5
    print(f"[*] Driving video: {total_frames} frames @ {fps}fps = {total_frames/fps:.2f}s")
    print(f"[*] Target: {target_frames} frames @ {fps}fps = {target_duration:.2f}s")
    
    tmp = output_video + ".tmp.mp4"
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(tmp, fourcc, fps, (w, h))
    
    i = 0
    while i < target_frames:
        frame = all_frames[i % len(all_frames)]
        out.write(frame)
        i += 1
    out.release()
    
    subprocess.run([
        "ffmpeg", "-y", "-i", tmp,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", output_video
    ], check=True, capture_output=True)
    os.remove(tmp)
    print(f"[+] Looped driving video: {output_video}")
    return fps


def run_liveportrait(avatar, driving_video, output_dir):
    """Run LivePortrait to animate avatar with natural motion."""
    print("\n[*] STAGE 1: Running LivePortrait animation...")
    os.makedirs(output_dir, exist_ok=True)
    
    cmd = [
        sys.executable, str(LP_DIR / "inference.py"),
        "-s", avatar,
        "-d", driving_video,
        "-o", output_dir,
        "--flag_crop_driving_video", "False",
    ]
    
    result = subprocess.run(cmd, cwd=str(LP_DIR), capture_output=False)
    if result.returncode != 0:
        raise RuntimeError("LivePortrait failed")
    
    # Find the output file
    output_files = list(Path(output_dir).rglob("*.mp4"))
    if not output_files:
        raise FileNotFoundError(f"No MP4 output found in {output_dir}")
    
    # Return the most recently modified
    latest = max(output_files, key=lambda f: f.stat().st_mtime)
    print(f"[+] LivePortrait output: {latest}")
    return str(latest)


def run_wav2lip(animated_video, audio_wav, output_file):
    """Run Wav2Lip to sync lips to narration on the animated video."""
    print("\n[*] STAGE 2: Running Wav2Lip lip sync...")
    
    cmd = [
        sys.executable, str(W2L_DIR / "inference.py"),
        "--checkpoint_path", str(W2L_DIR / "checkpoints" / "wav2lip_gan.pth"),
        "--face", animated_video,
        "--audio", audio_wav,
        "--outfile", output_file,
        "--resize_factor", "1",
        "--pads", "0", "20", "0", "0",
        "--wav2lip_batch_size", "128",
        "--face_det_batch_size", "16",
    ]
    
    subprocess.run(cmd, cwd=str(W2L_DIR), check=True)
    print(f"[+] Final lip-synced video: {output_file}")


if __name__ == "__main__":
    print("=" * 65)
    print("  THE GILDED MILE | FULL ANIMATION + LIP SYNC PIPELINE")
    print("=" * 65)
    
    # Step 1a: Loop driving video to audio length
    looped_driving = str(OUTPUT / "driving_looped.mp4")
    print("\n[*] Step 1a: Looping driving video to match audio duration...")
    loop_driving_video(DRIVING, looped_driving, AUDIO_DURATION)
    
    # Step 1b: Run LivePortrait with the looped driving video
    lp_animated = run_liveportrait(AVATAR, looped_driving, STAGE1_OUT_DIR)
    
    # Step 2: Run Wav2Lip on the LivePortrait output
    run_wav2lip(lp_animated, AUDIO_WAV, FINAL_OUT)
    
    # Report
    if os.path.exists(FINAL_OUT):
        size = os.path.getsize(FINAL_OUT)
        print(f"\n{'=' * 65}")
        print(f"  ✅ MISSION COMPLETE")
        print(f"  Output: {FINAL_OUT}")
        print(f"  Size: {size:,} bytes ({size/1024/1024:.1f} MB)")
        print(f"{'=' * 65}")
    else:
        print("[!] Output file not found - check errors above")
