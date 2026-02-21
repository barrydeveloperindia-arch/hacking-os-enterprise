import cv2
import json
import time
import numpy as np
import mss
import pygetwindow as gw
from datetime import datetime
from ultralytics import YOLO

# --- CONFIGURATION ---
STATS_FILE = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\cctv-intelligence\store_stats.json"
MODEL_PATH = "yolov8n.pt" 
LINE_Y_PCT = 0.5 
WINDOW_TITLE_TARGET = "VIGI PC Client"
SAFETY_EXCLUDES = ["ANTIGRAVITY", "CODE", "DOCKERFILE", "SENTINEL", "TERMINAL"]

def save_stats(data):
    try:
        with open(STATS_FILE, "w") as f:
            json.dump(data, f)
    except Exception as e:
        pass

def get_vigi_region():
    try:
        # Filter windows: Must have target title AND not have any safety exclusion words
        all_vigi_windows = gw.getWindowsWithTitle(WINDOW_TITLE_TARGET)
        valid_windows = []
        
        for w in all_vigi_windows:
            title_upper = w.title.upper()
            if any(exclude in title_upper for exclude in SAFETY_EXCLUDES):
                continue
            valid_windows.append(w)

        if valid_windows:
            # Pick the largest window that passed the filters
            vigi = sorted(valid_windows, key=lambda w: w.width * w.height, reverse=True)[0]
            if vigi.isMinimized:
                # Optional: vigi.restore() # Can be annoying, let's just skip if minimized
                return None
            return {"top": vigi.top, "left": vigi.left, "width": vigi.width, "height": vigi.height}
    except Exception as e:
        print(f"[!] Filter error: {e}")
    return None

def monitor():
    print("[*] Loading Mission Cortex: Surgical Isolation Mode...")
    model = YOLO(MODEL_PATH)
    sct = mss.mss()
    
    counts = {"in": 0, "out": 0, "date": str(datetime.now().date()), "status": "SURGICAL_LIVE"}
    track_history = {} 

    print(f"[*] Locked onto '{WINDOW_TITLE_TARGET}'. Ignoring all dev tools.")

    while True:
        region = get_vigi_region()
        
        if not region or region['width'] < 100:
            time.sleep(1)
            continue

        try:
            sct_img = sct.grab(region)
            frame = np.array(sct_img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

            h, w, _ = frame.shape
            line_y = int(h * LINE_Y_PCT)

            results = model.track(frame, persist=True, classes=[0], verbose=False)
            
            if results[0].boxes.id is not None:
                boxes = results[0].boxes.xywh.cpu().numpy()
                track_ids = results[0].boxes.id.int().cpu().tolist()

                for box, track_id in zip(boxes, track_ids):
                    bx, by, bw, bh = box
                    if track_id in track_history:
                        old_y = track_history[track_id]
                        if old_y < line_y and by >= line_y:
                            counts["in"] += 1
                            save_stats(counts)
                            print(f"[+] CUSTOMER ENTERED! (Net: {counts['in'] - counts['out']})")
                        elif old_y > line_y and by <= line_y:
                            counts["out"] += 1
                            save_stats(counts)
                            print(f"[-] PERSON EXITED!")

                    track_history[track_id] = by
                    cv2.rectangle(frame, (int(bx-bw/2), int(by-bh/2)), (int(bx+bw/2), int(by+bh/2)), (0, 255, 0), 2)

            # Mini Preview for safety
            preview = cv2.resize(frame, (320, 180))
            cv2.imshow("SENTINEL_MINI", preview)
            
            if cv2.waitKey(10) & 0xFF == ord("q"):
                break
        except Exception as e:
            time.sleep(1)

    cv2.destroyAllWindows()

if __name__ == "__main__":
    monitor()
