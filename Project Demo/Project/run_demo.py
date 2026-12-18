"""
Context-Guided Indic Machine Translation Demo Launcher
Starts the FastAPI server and opens the interactive React demo in your browser.
"""

import sys
import webbrowser
import threading
import time
from pathlib import Path

# Add backend directory to sys.path
backend_dir = Path(__file__).parent / "backend"
sys.path.append(str(backend_dir))

def open_browser():
    time.sleep(1.5)
    url = "http://localhost:8000"
    print(f"\nOpening {url} in your default browser...")
    webbrowser.open(url)

if __name__ == "__main__":
    import uvicorn
    threading.Thread(target=open_browser, daemon=True).start()
    print("=" * 65)
    print("  Context-Guided Meaning-Preserving Translation System")
    print("  Models: Qwen2.5-3B + LaBSE + IndicTrans2 Architecture")
    print("  Serving on http://localhost:8000")
    print("=" * 65)
    uvicorn.run("app:app", host="127.0.0.1", port=8000, app_dir=str(backend_dir), reload=False)
