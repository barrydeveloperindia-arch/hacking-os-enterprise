import json
import os
from datetime import datetime

# --- SHOWRUNNER CONFIG ---
CHANNEL_NAME = "The Gilded Mile"
SCRIPT_PATH = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile\active_scripts"

def ensure_dirs():
    if not os.path.exists(SCRIPT_PATH):
        os.makedirs(SCRIPT_PATH)

def generate_script(topic):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filename = f"script_{timestamp}.md"
    
    script_content = f"""# {CHANNEL_NAME} | AUTO-SCRIPT: {topic}
## Generation Date: {datetime.now().strftime("%D")}

### 🎥 The Hook (0-5s):
"I just found the ultimate glitch in the HDFC SmartBuy portal. While everyone is booking 5x points, I found a way to trigger 10x using THIS hidden voucher."

### 📝 The Script:
- (Visual): Tight crop on phone screen using the HDFC app.
- (Text): STOP BOOKING DIRECTLY.
- (Audio): Fast, energetic. "If you're booking flights on Infinia directly, you're literally burning money. Go to the 'Vouchers' section, grab a 'Cleartrip' multiplier, and then stack it with the 'Saturday Safari' offer."

### 📸 B-Roll Instructions:
1. Cinematic shot of a metal credit card hitting a marble table.
2. Screen recording of the specific voucher page.
3. You looking at the camera and nodding "Yes."

### 🏷️ Meta Data:
Keywords: HDFC Infinia, SmartBuy Hack, Reward Points, Indian Credit Cards
Status: READY FOR PRODUCTION
"""
    
    with open(os.path.join(SCRIPT_PATH, filename), "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print(f"[*] Gilded Mile Script Generated: {filename}")

if __name__ == "__main__":
    ensure_dirs()
    generate_script("HDFC SmartBuy Multiplier Hack")
