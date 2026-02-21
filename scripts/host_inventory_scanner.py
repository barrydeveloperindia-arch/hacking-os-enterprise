import cv2
import json
import time
import numpy as np
import mss
import pygetwindow as gw
from datetime import datetime
from ultralytics import YOLO

# --- CONFIGURATION ---
INVENTORY_FILE = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\cctv-intelligence\inventory.json"
MODEL_PATH = "yolov8n.pt" 
WINDOW_TITLE_TARGET = "VIGI PC Client"
SAFETY_EXCLUDES = ["ANTIGRAVITY", "CODE", "DOCKERFILE", "SENTINEL", "TERMINAL"]

# Optimized Shape-Surrogates for Store Items
CATEGORY_MAP = {
    39: "Beverages (Bottles)",
    28: "Beverages (Bulk Packs/Boxes)", # Suitcase = Box surrogate
    73: "Snacks (Crisps/Chocolates)",   # Book = Packet surrogate
    47: "Fresh Fruit (Apples/Pears)",
    49: "Fresh Fruit (Oranges/Citrus)",
    46: "Fresh Fruit (Bananas)"
}

def save_inventory(data):
    try:
        with open(INVENTORY_FILE, "w") as f:
            json.dump(data, f)
    except Exception as e:
        pass

def get_vigi_region():
    try:
        # Find all windows with VIGI in the title
        all_potential = gw.getWindowsWithTitle(WINDOW_TITLE_TARGET)
        valid_windows = []
        
        for w in all_potential:
            title_upper = w.title.upper()
            # If the window title contains our script name or IDE name, IGNORE IT
            if any(exclude in title_upper for exclude in SAFETY_EXCLUDES):
                continue
            # It must be the real VIGI app
            valid_windows.append(w)

        if valid_windows:
            print(f"[*] Found {len(valid_windows)} potential VIGI windows:")
            for i, w in enumerate(valid_windows):
                print(f"    {i+1}. Title: '{w.title}', Size: {w.width}x{w.height}")
            # Pick the largest one (the main VIGI monitor)
            vigi = sorted(valid_windows, key=lambda w: w.width * w.height, reverse=True)[0]
            if vigi.isMinimized:
                print(f"[!] Target window '{vigi.title}' is minimized. Skipping capture.")
                return None
            print(f"[*] Selected target window: '{vigi.title}' ({vigi.width}x{vigi.height})")
            return {"top": vigi.top, "left": vigi.left, "width": vigi.width, "height": vigi.height}
        else:
            print(f"[!] No valid '{WINDOW_TITLE_TARGET}' window found matching criteria.")
    except Exception as e:
        print(f"[!] Target search error: {e}")
    return None

def monitor():
    print("[*] Loading Mission Cortex: Inventory Scanner Mode...")
    model = YOLO(MODEL_PATH)
    sct = mss.mss()
    
    print(f"[*] Stock-Agent is ACTIVE. Target: {WINDOW_TITLE_TARGET}")

    while True:
        region = get_vigi_region()
        if not region:
            time.sleep(2)
            continue

        try:
            sct_img = sct.grab(region)
            frame = np.array(sct_img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

            # Detect Items with higher resolution for better shelf accuracy
            results = model.predict(frame, classes=list(CATEGORY_MAP.keys()), verbose=False, imgsz=1280)
            
            # Tally current shelf stock
            current_stock = {name: 0 for name in CATEGORY_MAP.values()}
            
            if results[0].boxes:
                classes = results[0].boxes.cls.int().cpu().tolist()
                for cls_id in classes:
                    if cls_id in CATEGORY_MAP:
                        name = CATEGORY_MAP[cls_id]
                        current_stock[name] += 1
                
                # Visual confirmation: BOLD NEON BOXES
                for box in results[0].boxes:
                    bx1, by1, bx2, by2 = box.xyxy[0].int().cpu().tolist()
                    cls_id = int(box.cls[0])
                    conf = float(box.conf[0])
                    
                    if cls_id in CATEGORY_MAP:
                        color = (0, 255, 0) # Neon Green for stock
                        label = f"{CATEGORY_MAP[cls_id]} {conf:.2f}"
                        
                        # Draw bold rectangle
                        cv2.rectangle(frame, (bx1, by1), (bx2, by2), color, 3)
                        
                        # Draw background for text to make it readable
                        cv2.rectangle(frame, (bx1, by1 - 20), (bx1 + 180, by1), color, -1)
                        cv2.putText(frame, label, (bx1 + 5, by1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

            # Save to shared intelligence (inventory.json)
            save_inventory({
                "items": current_stock,
                "last_updated": datetime.now().strftime("%H:%M:%S"),
                "status": "SCANNING"
            })

            # Show Inventory View (Enlarged for the USER)
            preview_title = "MISSION CORTEX | STOCK SCANNER"
            preview = cv2.resize(frame, (960, 540))
            cv2.imshow(preview_title, preview)
            
            # Auto-move the preview window to the bottom right to avoid mirroring
            try:
                p_win = gw.getWindowsWithTitle(preview_title)[0]
                import ctypes
                user32 = ctypes.windll.user32
                sw, sh = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
                # Move to corner if it's currently in the way
                p_win.moveTo(sw - 980, sh - 600) 
            except:
                pass
            
            if cv2.waitKey(100) & 0xFF == ord("q"):
                break
        except Exception as e:
            time.sleep(1)

    cv2.destroyAllWindows()

if __name__ == "__main__":
    monitor()
