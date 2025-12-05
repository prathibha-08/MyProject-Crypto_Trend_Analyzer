import subprocess
import time

# Start the scraper
print("🚀 Starting crypto scraper (main.py)...")
scraper = subprocess.Popen(["python", "main.py"])

# Give it a few seconds to start writing data
time.sleep(5)

# Start the live visualizer
print("📈 Starting live chart (live_visualizer.py)...")
visualizer = subprocess.Popen(["python", "live_visualizer.py"])

# Keep both running until manually stopped
try:
    scraper.wait()
    visualizer.wait()
except KeyboardInterrupt:
    print("\n🛑 Stopping both processes...")
    scraper.terminate()
    visualizer.terminate()
