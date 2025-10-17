import time
import requests
import concurrent.futures

urls = [
    "https://siyamahmmed.shop/4sec1.php",
    "https://siyamahmmed.shop/4sec2.php",
    "https://siyamahmmed.shop/4sec3.php",
    "https://siyamahmmed.shop/4sec4.php",
    "https://siyamahmmed.shop/4sec5.php",
    "https://siyamahmmed.shop/4sec6.php",
    "https://siyamahmmed.shop/4sec7.php",
    "https://siyamahmmed.shop/4sec8.php"
]

def call_url(url):
    try:
        response = requests.get(url, timeout=10)
        log = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [jimkar bot] {url} → {response.status_code}"
        print(log)
        with open("logs.txt", "a") as f:
            f.write(log + "\n")
    except Exception as e:
        log = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [jimkar bot] Error on {url}: {e}"
        print(log)
        with open("logs.txt", "a") as f:
            f.write(log + "\n")

while True:
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(urls)) as executor:
        executor.map(call_url, urls)
    time.sleep(4)