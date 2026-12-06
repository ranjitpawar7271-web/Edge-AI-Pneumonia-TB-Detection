
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

BASE = (
    "https://data.lhncbc.nlm.nih.gov/public/"
    "Tuberculosis-Chest-X-ray-Datasets/"
    "Shenzhen-Hospital-CXR-Set/ClinicalReadings/"
)

OUTPUT = Path("TB_dataset/ShenzhenSet/ClinicalReadings")
OUTPUT.mkdir(parents=True, exist_ok=True)

response = requests.get(BASE + "index.html", timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

files = [
    a["href"] for a in soup.find_all("a", href=True)
    if a["href"].lower().endswith(".txt")
]

print("Clinical files found:", len(files))

for filename in files:
    path = OUTPUT / filename

    if path.exists() and path.stat().st_size > 0:
        continue

    r = requests.get(urljoin(BASE, filename), timeout=60)
    r.raise_for_status()
    path.write_bytes(r.content)

print("Clinical readings downloaded:",
      len(list(OUTPUT.glob("*.txt"))))
