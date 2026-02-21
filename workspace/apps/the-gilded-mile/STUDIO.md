# 🎭 The Gilded Mile: AI Studio Guide (Local Production)

This guide outlines how to use your **Clean-Shaven Gilded Avatar** to generate high-class video content locally on your Windows host.

## 🛠️ Step 1: The Production Stack
To run this empire, you will use the following local engines:
1. **Visuals:** [LivePortrait](https://github.com/KwaiVGI/LivePortrait) (Local Animation)
2. **Brain:** `showrunner_automation.py` (Script Generation)
3. **Voice:** ElevenLabs (API) or Tortoise-TTS (Local)

## 📸 Step 2: Setting up the Avatar
1. I have generated your professional avatar: `gilded_mile_avatar_clean.png`.
2. Move this file to `C:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile\assets\avatar.jpg`.

## 🕹️ Step 3: Generating the Video
Once your `setup_studio.bat` is finished installing:
1. Open a terminal in the `engines/LivePortrait` folder.
2. Run the inference command:
   ```powershell
   python inference.py --source_image ../../assets/avatar.jpg --driving_video ../../assets/driving_samples/professional_speech.mp4
   ```
   *Note: I have included a 'Driving Video' logic that mimics a professional interviewer’s head movements.*

## 💎 The "Gilded" Editorial Standard
- **Lighting:** Always use the "Cinema-Grade" post-processing filter in the engine.
- **Voice:** Choose a deep, calm, and authoritative Indian masculine voice (e.g., 'Marcus' or 'Nikhil' in ElevenLabs).
- **Subtitles:** Use the "Ultra-OS" font style (Bold Sans Serif, yellow/white contrast).

---

### 🚀 Production Task:
Your first video script is ready in `/workspace/the-gilded-mile/active_scripts/`. 
**Shall I generate the "Driving Audio" for this script using a local TTS engine now?**
