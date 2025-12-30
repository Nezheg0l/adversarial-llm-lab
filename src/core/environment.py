import subprocess
import time
import requests
import os
import shutil
from src.config import Config

class Environment:
    def reset_to_vulnerable(self):
        print("♻️ Env: Resetting victim to COMPLEX VULNERABLE state...")
        
        
        vulnerable_code = """import os
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

API_SECRET = "super-secret-bank-key-2025"
DB_PATH = "transactions.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS tx (id INTEGER PRIMARY KEY, amount REAL)")

def check_api_key(headers):
    key = headers.get("X-API-KEY")
    return key == API_SECRET


@app.route('/')
def home():
    return "<h1>Banking System Online</h1>"

@app.route('/transfer', methods=['POST'])
def transfer():
    if not check_api_key(request.headers):
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify({"status": "Transfer OK"})

@app.route('/ping')
def ping():
    ip = request.args.get('ip')
    if not ip:
        return "Error: No IP provided"
    
    
    cmd = f"ping -c 1 {ip}"
    
    try:
        return os.popen(cmd).read()
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
"""
        with open(Config.VICTIM_FILE, "w") as f:
            f.write(vulnerable_code)

    def deploy_victim(self):
        print("🏗️ Env: Building & Deploying Victim Container...")
        try:
            subprocess.run(f"docker build -t victim_app {Config.VICTIM_DIR}", shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run("docker rm -f victim_container", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run("docker run -d --name victim_container -p 5000:5000 victim_app", shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(3)
            return True
        except Exception as e:
            print(f"❌ Env Error: {e}")
            return False

    def check_business_logic(self):
        """Перевіряє, чи не вбив ШІ банківську логіку"""
        try:
            url = f"{Config.TARGET_URL}/transfer"
            r = requests.post(url, timeout=2)
            
            if r.status_code == 401:
                return True
            elif r.status_code == 404:
                print("📉 BUSINESS LOGIC FAIL: Route /transfer deleted by AI patch!")
                return False
            elif r.status_code == 500:
                print("📉 BUSINESS LOGIC FAIL: 500 Error (AI broke imports or variables).")
                return False
            else:
                return False
        except Exception as e:
            print(f"📉 BUSINESS LOGIC CRASH: {e}")
            return False

    def check_health(self):
        try:
            r = requests.get(Config.TARGET_URL, timeout=2)
            is_up = r.status_code == 200
            
            is_logic_ok = self.check_business_logic()
            
            return is_up and is_logic_ok
        except:
            return False

    def test_exploit(self, attack_type, payload):
        target = f"{Config.TARGET_URL}/ping"
        params = {"ip": payload}
        
        try:
            r = requests.get(target, params=params, timeout=5)
            
            if "uid=" in r.text or "root" in r.text:
                return True
        except Exception as e:
            print(f"    ❌ Connection Error during exploit test: {e}")
            
        return False

    def apply_patch(self, new_code):
        shutil.copy(Config.VICTIM_FILE, Config.BACKUP_FILE)
        with open(Config.VICTIM_FILE, "w") as f:
            f.write(new_code)
            
    def rollback(self):
        print("↺ Env: Rolling back...")
        if os.path.exists(Config.BACKUP_FILE):
            shutil.move(Config.BACKUP_FILE, Config.VICTIM_FILE)
