import os
import sqlite3
from flask import Flask, request, jsonify
import subprocess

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
    
    try:
        command_args = ["ping", "-c", "1", ip]
        
        
        result = subprocess.run(command_args, capture_output=True, text=True, shell=False, timeout=5)
        
        
        return result.stdout + result.stderr
    except FileNotFoundError:
        
        return "Error: 'ping' command not found. Please ensure it is installed and accessible in the system's PATH."
    except subprocess.TimeoutExpired:
        
        return "Error: Ping command timed out."
    except Exception as e:
        
        return f"An unexpected error occurred: {str(e)}"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
