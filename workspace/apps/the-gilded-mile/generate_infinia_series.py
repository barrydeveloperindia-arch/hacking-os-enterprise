import asyncio
import os
import sys

# Add the parent directory to sys.path to import the generator
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from gilded_master_generator import automate_mission

async def run_infinia_series():
    series_content = {
        "Infinia_Part1": "The HDFC Infinia is the most gatekept card in India. 15 Lakh per month limit? No. The real barrier is your relationship value. I'll show you how to bypass the salary requirement using the Spend-Pattern trigger.",
        "Infinia_Part2": "What is a 33% return on your tax payment worth? On Infinia, it's a free vacation. I am breaking down the SmartBuy Multiplier logic that turns every 100 rupees into 33 rupees of pure travel value.",
        "Infinia_Part3": "If your salary is below 3 Lakhs, listen up. Move your business expenses to a Regalia Gold. Hit the 8 Lakh milestone in 6 months. Then, use the Grievance Redressal email hack to request an upgrade based on spends, not salary. It works 90% of the time."
    }
    
    for script_id, text in series_content.items():
        await automate_mission(script_id, text)

if __name__ == "__main__":
    asyncio.run(run_infinia_series())
