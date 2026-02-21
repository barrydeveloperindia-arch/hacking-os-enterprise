"""
THE GILDED MILE | Instagram Post-Production Engine v2.0
Turns a raw lip-synced clip into viral-ready Reels content:
  - Virtual camera cuts (zoom in/out, crop to face, wide shots)
  - Kinetic text pop-ups for key stats (like CapCut)
  - Word-by-word auto-captions burned into video
  - Dynamic zoom pulses on beat
  - Animated lower-third branding bar
"""

import os, sys, json, math, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import cv2
import subprocess

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE = Path(r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile")
FONT_DIR = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"

# ── Font Setup ─────────────────────────────────────────────────────────────────
def get_font(size, bold=False):
    candidates = ["Montserrat-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "impact.ttf", "arial.ttf"]
    for name in candidates:
        p = FONT_DIR / name
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

# ── Color palette ──────────────────────────────────────────────────────────────
GOLD       = (212, 175, 55)
WHITE      = (255, 255, 255)
BLACK      = (0, 0, 0)
DARK_BG    = (10, 10, 10)
GOLD_GLOW  = (255, 215, 80)

# ── Script timed cues ──────────────────────────────────────────────────────────
# format: (start_sec, end_sec, text, style)
# style: "STAT" = big gold pop-up | "CAPTION" = subtitle | "LOWER" = lower third
TIMED_CUES = [
    # Hook
    (0.5, 3.0,  "HDFC INFINIA", "STAT"),
    # NRV reveal
    (4.0, 6.5,  "It's not your salary.\nIt's your SHADOW.", "STAT"),
    (6.5, 9.0,  "Relationship Value (NRV)", "STAT"),
    # Spend pattern
    (9.5, 12.5, "The 'Spend-Pattern'\nTRIGGER ⚡", "STAT"),
    # Regalia trap
    (13.0, 15.5,"You're stuck in the\nREGALIA TRAP", "STAT"),
    # CTA
    (16.0, 18.5,"Follow → The Gilded Mile", "LOWER"),
]

# ── Virtual Camera Cuts ────────────────────────────────────────────────────────
# Each cut: (start_sec, end_sec, zoom, pan_x_pct, pan_y_pct)
# zoom=1.0 = full frame, zoom=1.4 = 40% zoomed in (close-up)
CAMERA_CUTS = [
    (0.0,  3.0,  1.0,  0.0,  0.0),   # Wide shot
    (3.0,  6.0,  1.35, 0.0, -0.05),  # Close-up face
    (6.0,  9.0,  1.0,  0.0,  0.0),   # Back to wide
    (9.0,  12.0, 1.45, 0.02, -0.08), # Extreme close-up
    (12.0, 15.0, 1.1,  -0.03, 0.0),  # Slight right lean
    (15.0, 18.7, 1.0,  0.0,  0.0),   # Wide for CTA
]


def lerp(a, b, t):
    return a + (b - a) * t


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def apply_virtual_camera(frame, t, cuts):
    """Apply zoom/pan to simulate camera movement."""
    h, w = frame.shape[:2]
    
    # Find active cut
    zoom, pan_x, pan_y = 1.0, 0.0, 0.0
    for i, (s, e, z, px, py) in enumerate(cuts):
        if s <= t < e:
            # Smooth transition in first 0.3s of each cut
            progress = (t - s) / max(e - s, 0.001)
            blend = ease_in_out(min(progress * 5, 1.0))  # Snap in 0.2s
            zoom = z
            pan_x = px
            pan_y = py
            break
    
    if zoom == 1.0 and pan_x == 0.0 and pan_y == 0.0:
        return frame
    
    # Compute crop region
    crop_w = int(w / zoom)
    crop_h = int(h / zoom)
    
    cx = w // 2 + int(pan_x * w)
    cy = h // 2 + int(pan_y * h)
    
    x1 = max(0, cx - crop_w // 2)
    y1 = max(0, cy - crop_h // 2)
    x1 = min(x1, w - crop_w)
    y1 = min(y1, h - crop_h)
    
    cropped = frame[y1:y1+crop_h, x1:x1+crop_w]
    return cv2.resize(cropped, (w, h), interpolation=cv2.INTER_LINEAR)


def draw_stat_popup(frame_pil, text, alpha, frame_w, frame_h):
    """Draw a big kinetic stat pop-up (CapCut style)."""
    draw = ImageDraw.Draw(frame_pil, 'RGBA')
    
    lines = text.split('\n')
    font_size = max(36, int(frame_h * 0.072))
    font = get_font(font_size, bold=True)
    
    # Measure total height
    line_heights = []
    line_widths = []
    for line in lines:
        bbox = font.getbbox(line)
        lw = bbox[2] - bbox[0]
        lh = bbox[3] - bbox[1]
        line_widths.append(lw)
        line_heights.append(lh)
    
    total_h = sum(line_heights) + (len(lines) - 1) * 14
    max_w = max(line_widths) + 60
    pad = 22
    
    # Center horizontally, upper-middle vertically
    box_x = (frame_w - max_w) // 2
    box_y = int(frame_h * 0.12)
    
    # Animated scale (pop in)
    scale = min(1.0, alpha * 2.5)
    scale = ease_in_out(scale)
    
    # Dark semi-transparent background pill
    bg_alpha = int(200 * alpha)
    overlay = Image.new('RGBA', frame_pil.size, (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    odraw.rounded_rectangle(
        [box_x - pad, box_y - pad, box_x + max_w + pad, box_y + total_h + pad],
        radius=18,
        fill=(0, 0, 0, bg_alpha)
    )
    frame_pil = Image.alpha_composite(frame_pil.convert('RGBA'), overlay)
    draw = ImageDraw.Draw(frame_pil)
    
    # Gold accent line on left
    draw.rectangle(
        [box_x - pad, box_y - pad, box_x - pad + 5, box_y + total_h + pad],
        fill=GOLD_GLOW + (int(255 * alpha),)
    )
    
    # Draw text lines
    y = box_y
    for line, lw, lh in zip(lines, line_widths, line_heights):
        x = (frame_w - lw) // 2
        text_alpha = int(255 * alpha)
        # Shadow
        draw.text((x + 2, y + 2), line, font=font, fill=(0, 0, 0, text_alpha // 2))
        # Gold text
        draw.text((x, y), line, font=font, fill=GOLD_GLOW + (text_alpha,))
        y += lh + 14
    
    return frame_pil


def draw_lower_third(frame_pil, text, alpha, frame_w, frame_h):
    """Animated lower-third branding bar."""
    draw = ImageDraw.Draw(frame_pil, 'RGBA')
    
    font_b = get_font(int(frame_h * 0.045), bold=True)
    font_s = get_font(int(frame_h * 0.028))
    
    bar_h = int(frame_h * 0.13)
    bar_y = int(frame_h * 0.82)
    slide_offset = int((1 - alpha) * frame_w * 0.5)
    
    overlay = Image.new('RGBA', frame_pil.size, (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    
    # Main bar
    odraw.rectangle(
        [slide_offset, bar_y, frame_w + slide_offset, bar_y + bar_h],
        fill=(10, 10, 10, int(230 * alpha))
    )
    # Gold accent top edge
    odraw.rectangle(
        [slide_offset, bar_y, frame_w + slide_offset, bar_y + 4],
        fill=GOLD + (int(255 * alpha),)
    )
    
    frame_pil = Image.alpha_composite(frame_pil.convert('RGBA'), overlay)
    draw = ImageDraw.Draw(frame_pil)
    
    main_text = "THE GILDED MILE"
    sub_text = text
    
    draw.text((30 + slide_offset, bar_y + 14), main_text, font=font_b, fill=GOLD + (int(255 * alpha),))
    draw.text((32 + slide_offset, bar_y + 14 + int(frame_h * 0.05)), sub_text, font=font_s, fill=WHITE + (int(200 * alpha),))
    
    return frame_pil


def draw_caption_bar(frame_pil, caption_text, frame_w, frame_h):
    """Word-by-word captions at bottom (CapCut style) – white bold on dark pill."""
    if not caption_text.strip():
        return frame_pil
    
    font_size = max(28, int(frame_h * 0.055))
    font = get_font(font_size, bold=True)
    draw = ImageDraw.Draw(frame_pil)
    
    # Wrap text
    max_chars = int(frame_w / (font_size * 0.55))
    words = textwrap.fill(caption_text, width=max_chars)
    
    bbox = font.getbbox(words)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    pad = 16
    x = (frame_w - tw) // 2
    y = int(frame_h * 0.88)
    
    draw.rounded_rectangle(
        [x - pad, y - pad // 2, x + tw + pad, y + th + pad // 2],
        radius=10,
        fill=(0, 0, 0, 180)
    )
    # Shadow
    draw.text((x + 2, y + 2), words, font=font, fill=(0, 0, 0, 200))
    draw.text((x, y), words, font=font, fill=WHITE)
    
    return frame_pil


def get_caption_at_time(t, captions):
    """Return the active caption text at time t."""
    for c_start, c_end, text in captions:
        if c_start <= t < c_end:
            return text
    return ""


def add_instagram_branding(frame_pil, frame_w, frame_h):
    """Subtle top vignette + bottom gradient for cinematic look."""
    overlay = Image.new('RGBA', (frame_w, frame_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Top cinematic bar
    for i in range(60):
        alpha = int(180 * (1 - i / 60))
        draw.rectangle([0, i, frame_w, i + 1], fill=(0, 0, 0, alpha))
    
    # Bottom gradient
    for i in range(100):
        alpha = int(120 * (i / 100))
        y = frame_h - 100 + i
        draw.rectangle([0, y, frame_w, y + 1], fill=(0, 0, 0, alpha))
    
    return Image.alpha_composite(frame_pil.convert('RGBA'), overlay)


def process_video(
    input_video: str,
    output_video: str,
    captions: list = None,      # [(start, end, text), ...]
    timed_cues: list = None,
    camera_cuts: list = None,
):
    """
    Main post-production processor.
    Adds virtual camera cuts, stat pop-ups, captions, branding to a video.
    """
    cap = cv2.VideoCapture(input_video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # For Reels: portrait 9:16
    out_h = max(h, 1080)
    out_w = int(out_h * 9 / 16)
    if out_w % 2 != 0: out_w += 1
    
    print(f"[POST] Input: {w}x{h} @ {fps}fps | Output: {out_w}x{out_h}")
    
    cues = timed_cues or TIMED_CUES
    cuts = camera_cuts or CAMERA_CUTS
    caps = captions or []
    
    tmp_video = output_video + ".tmp.mp4"
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(tmp_video, fourcc, fps, (out_w, out_h))
    
    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        t = frame_idx / fps
        
        # 1. Apply virtual camera
        frame = apply_virtual_camera(frame, t, cuts)
        
        # 2. Resize/letterbox to Reels format (9:16)
        scale = out_h / frame.shape[0]
        new_w = int(frame.shape[1] * scale)
        frame_resized = cv2.resize(frame, (new_w, out_h))
        
        # Center-crop to 9:16
        if new_w > out_w:
            x_off = (new_w - out_w) // 2
            frame_resized = frame_resized[:, x_off:x_off+out_w]
        else:
            canvas = np.zeros((out_h, out_w, 3), dtype=np.uint8)
            x_off = (out_w - new_w) // 2
            canvas[:, x_off:x_off+new_w] = frame_resized
            frame_resized = canvas
        
        # Convert to PIL for compositing
        pil = Image.fromarray(cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB))
        
        # 3. Instagram branding vignette
        pil = add_instagram_branding(pil, out_w, out_h)
        
        # 4. Timed cues (stat pop-ups / lower thirds)
        for (cs, ce, ctext, ctype) in cues:
            if cs <= t < ce:
                cue_progress = (t - cs) / max(ce - cs, 0.001)
                # Fade in (first 20%) and out (last 20%)
                if cue_progress < 0.2:
                    alpha = cue_progress / 0.2
                elif cue_progress > 0.8:
                    alpha = (1 - cue_progress) / 0.2
                else:
                    alpha = 1.0
                alpha = ease_in_out(min(1.0, alpha))
                
                if ctype == "STAT":
                    pil = draw_stat_popup(pil, ctext, alpha, out_w, out_h)
                elif ctype == "LOWER":
                    pil = draw_lower_third(pil, ctext, alpha, out_w, out_h)
        
        # 5. Word-by-word caption
        caption = get_caption_at_time(t, caps)
        if caption:
            pil = draw_caption_bar(pil, caption, out_w, out_h)
        
        # Write frame
        out_frame = cv2.cvtColor(np.array(pil.convert('RGB')), cv2.COLOR_RGB2BGR)
        writer.write(out_frame)
        frame_idx += 1
        
        if frame_idx % 25 == 0:
            print(f"  [{frame_idx}/{total_frames}] t={t:.1f}s", end='\r')
    
    cap.release()
    writer.release()
    print(f"\n[POST] Frames done. Muxing audio...")
    
    # Extract original audio from input_video using ffmpeg
    subprocess.run([
        "ffmpeg", "-y",
        "-i", tmp_video,
        "-i", input_video,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "fast",
        "-c:a", "aac", "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        output_video
    ], capture_output=True)
    
    os.remove(tmp_video)
    print(f"[POST] Done: {output_video}")


# ── Whisper-based auto captions ────────────────────────────────────────────────
def generate_captions(audio_file: str) -> list:
    """Use Whisper to generate word-level timestamps for captions."""
    try:
        import whisper
        print("[POST] Generating captions with Whisper...")
        model = whisper.load_model("base")
        result = model.transcribe(audio_file, word_timestamps=True)
        
        captions = []
        # Group into ~3-4 word chunks
        all_words = []
        for seg in result.get("segments", []):
            for w in seg.get("words", []):
                all_words.append(w)
        
        chunk_size = 4
        for i in range(0, len(all_words), chunk_size):
            chunk = all_words[i:i+chunk_size]
            if not chunk:
                continue
            start = chunk[0]["start"]
            end = chunk[-1]["end"]
            text = " ".join(w["word"].strip() for w in chunk)
            captions.append((start, end, text))
        
        print(f"[POST] Generated {len(captions)} caption chunks")
        return captions
    except Exception as e:
        print(f"[POST] Captions skipped: {e}")
        return []


if __name__ == "__main__":
    INPUT  = str(BASE / "output" / "GILDED_LIPSYNC_Part1.mp4")
    AUDIO  = str(BASE / "output" / "Infinia_Part1_narration.wav")
    OUTPUT = str(BASE / "output" / "GILDED_REELS_Part1.mp4")
    
    print("=" * 65)
    print("  THE GILDED MILE | POST-PRODUCTION ENGINE v2.0")
    print("  Adding: Camera cuts, stat pop-ups, captions, branding")
    print("=" * 65)
    
    # Generate captions
    captions = generate_captions(AUDIO)
    
    # Run post-production
    process_video(
        input_video=INPUT,
        output_video=OUTPUT,
        captions=captions,
    )
    
    size = os.path.getsize(OUTPUT) if os.path.exists(OUTPUT) else 0
    print(f"\n✅ REELS-READY: {OUTPUT} ({size/1024/1024:.1f} MB)")
