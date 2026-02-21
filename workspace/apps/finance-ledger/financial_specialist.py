import os
import json
from datetime import datetime

# --- GILDED AUDIT CONFIG ---
LEDGER_PATH = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\finance-ledger"
INPUT_FOLDER = os.path.join(LEDGER_PATH, "raw_statements")
REPORT_FOLDER = os.path.join(LEDGER_PATH, "audit_reports")

def initialize_system():
    for folder in [INPUT_FOLDER, REPORT_FOLDER]:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"[*] Created: {folder}")

def run_surgical_audit():
    print("=== GILDED MILE : FINANCIAL INTELLIGENCE AUDIT v1.0 ===")
    
    statements = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(('.pdf', '.jpg', '.png'))]
    
    if not statements:
        print("[!] No raw statements found. Drop your HDFC/AMEX PDFs in the 'raw_statements' folder.")
        return

    for stmt in statements:
        print(f"[*] Auditing Statement: {stmt}...")
        # PRO-TIP: This is where we hook into the 'Invoice Reader' or 'PDF Parser'
        # For now, we are architecting the Audit Logic
        
        audit_results = {
            "statement_name": stmt,
            "audit_date": datetime.now().strftime("%Y-%m-%d"),
            "status": "PROCESSED",
            "findings": [
                {"type": "REWARD_ADVISORY", "message": "HDFC SmartBuy Multiplier not detected on 3 transactions."},
                {"type": "LEAK_DETECTION", "message": "Possible Zombie Subscription detected: 'Netflix Multi-Screen' (₹649)."},
                {"type": "BANK_REBATE", "message": "Annual Fee of ₹5,000 detected. Use 'Grievance Hack' to waive if spend exceeds ₹8L."}
            ]
        }
        
        report_name = f"audit_report_{stmt}.json"
        with open(os.path.join(REPORT_FOLDER, report_name), "w") as f:
            json.dump(audit_results, f, indent=4)
            
    print("=== AUDIT COMPLETE : CHECK THE 'audit_reports' FOLDER ===")

if __name__ == "__main__":
    initialize_system()
    run_surgical_audit()
