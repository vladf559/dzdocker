import requests
import time

for i in range(5):
    try:
        r = requests.get("http://container1:6767/", timeout=5)
        print(f"✅ Attempt {i+1}: {r.status_code} - {r.text}")
    except Exception as e:
        print(f"❌ Attempt {i+1}: {e}")
    time.sleep(3)