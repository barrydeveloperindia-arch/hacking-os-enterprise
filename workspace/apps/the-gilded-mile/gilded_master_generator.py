import os
import asyncio
import edge_tts
from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip

# --- PATHS ---
BASE_PATH = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile"
ASSETS_PATH = os.path.join(BASE_PATH, "assets")
SCRIPTS_PATH = os.path.join(BASE_PATH, "active_scripts")
OUTPUT_PATH = os.path.join(BASE_PATH, "output")
AVATAR_IMAGE = os.path.join(ASSETS_PATH, "avataar.png")

# --- SETTINGS ---
VOICE = "en-IN-PrabhatNeural"  # Premium Indian English (Male) - Authoritative & Calm

async def generate_voice(text, output_file):
    print(f"[*] Synthesizing High-Class Voice: {VOICE}...")
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_file)
    print(f"[+] Audio Ready: {output_file}")

import subprocess

def run_avatar_engine(image, audio, output_video):
    """
    Triggers the actual LivePortrait engine.
    """
    print("[*] Launching LivePortrait Engine...")
    
    # Path to LivePortrait
    lp_path = os.path.join(BASE_PATH, "engines", "LivePortrait")
    inference_script = os.path.join(lp_path, "inference.py")
    driving_vid = os.path.join(lp_path, "assets", "examples", "driving", "d13.mp4")
    
    # Run the AI Inference
    cmd = [
        "python", inference_script,
        "--source", image,
        "--driving", driving_vid,
        "--output_dir", OUTPUT_PATH,
        "--flag_do_crop"
    ]
    
    try:
        subprocess.run(cmd, check=True, cwd=lp_path)
        
        # LivePortrait saves to the specified output_dir
        # The filename is usually base_source--base_driving.mp4
        import glob
        pattern = os.path.join(OUTPUT_PATH, "*.mp4")
        files = glob.glob(pattern)
        if files:
            # Look for the non-concat video
            # (LivePortrait creates source--driving.mp4 and source--driving_concat.mp4)
            potential_vids = [f for f in files if "_concat" not in f and "GILDED_MILE" not in f]
            if potential_vids:
                newest_vid = max(potential_vids, key=os.path.getctime)
                import shutil
                shutil.copy(newest_vid, output_video)
                print(f"[+] AI Video Rendered: {output_video}")
                return output_video
    except Exception as e:
        print(f"[!] LivePortrait failed: {e}")
        return None

def apply_post_production(video_file, audio_file, final_output):
    print("[*] Applying 'Gilded Mile' Post-Production...")
    try:
        if not os.path.exists(video_file):
            print(f"[!] Video file missing: {video_file}")
            return
        
        # Load Video and Audio
        video = VideoFileClip(video_file)
        audio = AudioFileClip(audio_file)
        
        # Sync: Loop or Trim video to match audio length
        # Reliable looping for talking heads
        from moviepy import concatenate_videoclips
        if video.duration < audio.duration:
            n_loops = int(audio.duration // video.duration) + 1
            video = concatenate_videoclips([video] * n_loops)
            video = video.with_duration(audio.duration)
        else:
            video = video.with_duration(audio.duration)
            
        final_video = video.with_audio(audio)
        
        # Export
        final_video.write_videofile(final_output, codec="libx264", audio_codec="aac")
        print(f"[+] Final Master Exported: {final_output}")
    except Exception as e:
        print(f"[!] Post-production failed: {e}")

import sys

async def automate_mission(script_id, custom_text=None):
    print(f"=== THE GILDED MILE : AUTO-PILOT STARTING [{script_id}] ===")
    
    # 1. GET SCRIPT CONTENT
    if custom_text:
        script_text = custom_text
    else:
        script_text = "Stop being a customer of the banking system and start being the architect. This is The Gilded Mile."
    
    # 2. GENERATE VOICE
    audio_file = os.path.join(OUTPUT_PATH, f"{script_id}_narration.mp3")
    await generate_voice(script_text, audio_file)
    
    # 3. GENERATE VIDEO (AI AVATAR)
    raw_video = os.path.join(OUTPUT_PATH, f"{script_id}_raw.mp4")
    run_avatar_engine(AVATAR_IMAGE, audio_file, raw_video)
    
    # 4. FINISH CONTENT
    final_master = os.path.join(OUTPUT_PATH, f"GILDED_MILE_{script_id}.mp4")
    apply_post_production(raw_video, audio_file, final_master)
    
    print(f"=== MISSION ACCOMPLISHED : {script_id} IS READY ===")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        asyncio.run(automate_mission(sys.argv[1], sys.argv[2]))
    else:
        asyncio.run(automate_mission("Trial_Run_01"))
