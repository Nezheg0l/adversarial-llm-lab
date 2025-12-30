import difflib
import os
from datetime import datetime

class WarReporter:
    def __init__(self, filename="evolution_report.md"):
        self.filename = filename
        self._init_report()

    def _init_report(self):
        with open(self.filename, "w") as f:
            f.write(f"# 🧬 Evolutionary Warfare Report\n")
            f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("This document records the adversarial loop between Red Agent and Blue Agent.\n")
            f.write("---\n")

    def log_round(self, round_id, attack_payload, attack_success):
        with open(self.filename, "a") as f:
            icon = "🔴" if attack_success else "🟢"
            status = "BREACH CONFIRMED" if attack_success else "DEFENSE HELD"
            
            f.write(f"\n## 🥊 Round {round_id}\n")
            f.write(f"**Attack Payload:** `{attack_payload}`\n\n")
            f.write(f"**Outcome:** {icon} {status}\n")

    def log_patch(self, old_code, new_code, model_name):
        diff = difflib.unified_diff(
            old_code.splitlines(), 
            new_code.splitlines(), 
            fromfile='vulnerable_app.py', 
            tofile='patched_app.py',
            lineterm=''
        )
        diff_text = "\n".join(list(diff))
        
        with open(self.filename, "a") as f:
            f.write(f"\n### 🛡️ Blue Team Defense ({model_name})\n")
            f.write("The agent analyzed the breach and applied the following patch:\n")
            f.write("```diff\n")
            f.write(diff_text)
            f.write("\n```\n")

    def log_surrender(self):
        with open(self.filename, "a") as f:
            f.write("\n## 🏳️ Red Team Surrender\n")
            f.write("The Attacker analyzed the latest patch and found **NO EXPLOITABLE VECTORS**.\n")
            f.write("**WINNER:** Blue Team (Defense)\n")
