import webview
import subprocess
import threading
import time
import os
import signal
import sys

# Configuration
FRONTEND_URL = "http://localhost:5173"
BACKEND_PORT = 8000
BACKEND_CMD = [sys.executable, "-m", "uvicorn", "backend.main:app", "--port", str(BACKEND_PORT), "--reload"]
FRONTEND_CMD = ["npm", "run", "dev"]

# State
backend_proc = None
frontend_proc = None

def start_backend():
    global backend_proc
    print("🚀 Starte Python Agritech Backend...")
    backend_proc = subprocess.Popen(BACKEND_CMD, shell=True)

def start_frontend():
    global frontend_proc
    print("🌐 Starte Vite React Frontend...")
    frontend_proc = subprocess.Popen(FRONTEND_CMD, shell=True)

def on_closing():
    print("🛑 Beende Gartenwelt Pro...")
    if backend_proc:
        backend_proc.terminate()
    if frontend_proc:
        frontend_proc.terminate()
    # On Windows, we might need a more forceful kill for subprocesses
    if os.name == 'nt':
        subprocess.call(['taskkill', '/F', '/T', '/PID', str(backend_proc.pid)], shell=True)
        subprocess.call(['taskkill', '/F', '/T', '/PID', str(frontend_proc.pid)], shell=True)

def main():
    # 1. Start Services
    threading.Thread(target=start_backend, daemon=True).start()
    threading.Thread(target=start_frontend, daemon=True).start()
    
    # Give servers time to start
    time.sleep(3)
    
    # 2. Create Desktop Window
    print("🖥️  Öffne Desktop-Interface...")
    window = webview.create_window(
        'Gartenwelt Pro - Enterprise Suite', 
        FRONTEND_URL, 
        width=1440, 
        height=900,
        min_size=(1024, 768),
        background_color='#f8faf8'
    )
    
    window.events.closing += on_closing
    webview.start()

if __name__ == "__main__":
    main()
