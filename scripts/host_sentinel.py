import cv2
import json
import time
import os
from datetime import datetime
from ultralytics import YOLO

# --- CONFIGURATION ---
# Based on your screenshot: Channel 1 is 192.168.0.2
RTSP_URL = "rtsp://admin:your_password@192.168.0.2:554/stream1" 
# Path to the shared workspace file (Host-side path)
STATS_FILE = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\cctv-intelligence\store_stats.json"
MODEL_PATH = "yolov8n.pt" 

# Tripwire Position (as percentage of frame height/width)
LINE_Y_PCT = 0.6 

def save_stats(data):
    try:
        with open(STATS_FILE, "w") as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Error saving stats: {e}")

def monitor():
    print("[*] Loading Vision Cortex AI...")
    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(RTSP_URL)
    
    counts = {"in": 0, "out": 0, "date": str(datetime.now().date()), "status": "LIVE"}
    track_history = {} 

    print(f"[*] Connecting to VIGI Sentinel at {RTSP_URL}...")

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("[!] Stream lost. Retrying...")
            time.sleep(5)
            cap = cv2.VideoCapture(RTSP_URL)
            continue

        h, w, _ = frame.shape
        line_y = int(h * LINE_Y_PCT)

        # Run AI Tracking
        results = model.track(frame, persist=True, classes=[0], verbose=False)
        
        if results[0].boxes.id is not None:
            boxes = results[0].boxes.xywh.cpu().numpy()
            track_ids = results[0].boxes.id.int().cpu().tolist()

            for box, track_id in zip(boxes, track_ids):
                bx, by, bw, bh = box
                
                # Check for crossing
                if track_id in track_history:
                    old_y = track_history[track_id]
                    
                    if old_y < line_y and by >= line_y:
                        counts["in"] += 1
                        print(f"[+] CUSTOMER ENTERED! (Total: {counts['in']})")
                        save_stats(counts)
                    elif old_y > line_y and by <= line_y:
                        counts["out"] += 1
                        print(f"[-] PERSON EXITED! (Total: {counts['out']})")
                        save_stats(counts)

                track_history[track_id] = by
                
                # Visuals for the Host Window
                cv2.rectangle(frame, (int(bx-bw/2), int(by-bh/2)), (int(bx+bw/2), int(by+bh/2)), (0, 255, 0), 2)
                cv2.putText(frame, f"Person {track_id}", (int(bx-bw/2), int(by-bh/2)-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Draw Tripwire
        cv2.line(frame, (0, line_y), (w, line_y), (255, 0, 0), 3)
        cv2.putText(frame, "VIRTUAL TRIPWIRE (SENTINEL)", (20, line_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        
        # Dashboard Overlay
        cv2.putText(frame, f"IN: {counts['in']}  OUT: {counts['out']}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 3)

        cv2.imshow("HACKING-OS-ULTRA | VISION CORTEX", frame)
        
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    monitor()
