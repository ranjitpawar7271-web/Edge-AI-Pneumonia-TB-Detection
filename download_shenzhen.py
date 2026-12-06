
import os
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor, as_completed

# Official Shenzhen dataset URL
BASE_URL = (
    "https://data.lhncbc.nlm.nih.gov/public/"
    "Tuberculosis-Chest-X-ray-Datasets/"
    "Shenzhen-Hospital-CXR-Set/"
)

# Download location
OUTPUT_DIR = "TB_dataset/ShenzhenSet/CXR_png"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Get official image index
index_url = urljoin(BASE_URL, "CXR_png/index.html")

response = requests.get(index_url, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extract PNG filenames
filenames = [
    a["href"]
    for a in soup.find_all("a", href=True)
    if re.fullmatch(r"CHNCXR_\d+_[01]\.png", a["href"])
]

print("Images found:", len(filenames))


def download_image(filename):
    path = os.path.join(OUTPUT_DIR, filename)

    # Skip existing files
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return "Already exists: " + filename

    url = urljoin(BASE_URL, "CXR_png/" + filename)

    try:
        r = requests.get(url, timeout=90)
        r.raise_for_status()

        # Validate PNG file
        if not r.content.startswith(b"\x89PNG\r\n\x1a\n"):
            return "Invalid PNG: " + filename

        with open(path, "wb") as f:
            f.write(r.content)

        return "Downloaded: " + filename

    except Exception as e:
        return f"FAILED: {filename} - {e}"


# Download using 3 workers
with ThreadPoolExecutor(max_workers=3) as executor:

    futures = [
        executor.submit(download_image, name)
        for name in filenames
    ]

    for future in as_completed(futures):
        print(future.result())


# Final verification
downloaded = len([
    f for f in os.listdir(OUTPUT_DIR)
    if f.lower().endswith(".png")
])

print("\nDownload process completed.")
print("Total images listed:", len(filenames))
print("Images downloaded/present:", downloaded)
