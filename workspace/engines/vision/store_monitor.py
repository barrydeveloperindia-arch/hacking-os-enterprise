import cv2
import json
import time
import requests
from datetime import datetime
from ultralytics import YOLO

# --- CONFIGURATION ---
# Based on your screenshot: Channel 1 is 192.168.0.2
RTSP_URL = "rtsp://admin:your_password@192.168.0.2:554/stream1" 
LOG_FILE = "/workspace/store_stats.json"
MODEL_PATH = "yolov8n.pt" 
DISCORD_WEBHOOK = "YOUR_DISCORD_WEBHOOK_URL_HERE"

# Tripwire Position (as percentage of frame height/width)
LINE_Y = 0.6 

def send_notification(message):
    if "YOUR_DISCORD" in DISCORD_WEBHOOK:
        return
    payload = {"content": f"🔔 **Store Sentinel Notification**\n{message}"}
    try:
        requests.post(DISCORD_WEBHOOK, json=payload)
    except Exception as e:
        print(f"[!] Notification failed: {e}")

def monitor_store():
    print(f"[*] Loading AI Model...")
    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(RTSP_URL)
    
    counts = {"in": 0, "out": 0, "date": str(datetime.now().date())}
    track_history = {} 

    print(f"[*] Starting Sentinel on {RTSP_URL}...")
    send_notification("🚀 Store Sentinel is ONLINE and monitoring Channel 1.")

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("[!] Stream lost. Retrying in 5s...")
            time.sleep(5)
            cap = cv2.VideoCapture(RTSP_URL)
            continue

        results = model.track(frame, persist=True, classes=[0], verbose=False)
        
        if results[0].boxes.id is not None:
            boxes = results[0].boxes.xywh.cpu().numpy()
            track_ids = results[0].boxes.id.int().cpu().tolist()

            for box, track_id in zip(boxes, track_ids):
                x, y, w, h = box
                norm_y = y / frame.shape[0]

                if track_id in track_history:
                    old_y = track_history[track_id]
                    
                    if old_y < LINE_Y and norm_y >= LINE_Y:
                        counts["in"] += 1
                        msg = f"🆕 **Customer Entered!** (Total today: {counts['in']})"
                        print(f"[+] {msg}")
                        send_notification(msg)
                        save_stats(counts)
                    elif old_y > LINE_Y and norm_y <= LINE_Y:
                        counts["out"] += 1
                        print(f"[-] Person Exited! Total Out: {counts['out']}")
                        save_stats(counts)

                track_history[track_id] = norm_y

        if len(track_history) > 100:
            track_history.clear()

    cap.release()

def save_stats(data):
    with open(LOG_FILE, "w") as f:
        json.dump(data, f)

if __name__ == "__main__":
    monitor_store()
