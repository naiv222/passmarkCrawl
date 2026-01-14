import requests
from bs4 import BeautifulSoup
import csv

headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36"}

rows = []

url = "https://www.videocardbenchmark.net/high_end_gpus.html"
res = requests.get(url, headers = headers)
res.raise_for_status()

soup = BeautifulSoup(res.text, "lxml")

gpuup = soup.find("div", class_="chart_body")
gpubodys = gpuup.find("ul").find_all("li")

for gpubody in gpubodys:
    gpu_details = gpubody.find_all("a")

    for gpu_detail in gpu_details:
        name_tag = gpu_detail.find("span", class_ = "prdname")
        score_tag = gpu_detail.find("span", class_ = "count")
        price_tag = gpu_detail.find("span", class_ = "price-neww")

        if not name_tag or not score_tag:
            continue

        gpu_name = name_tag.get_text(strip=True)
        gpu_value = score_tag.get_text(strip=True).replace(",", "")
        gpu_price = price_tag.get_text(strip=True) if price_tag else ""

        print(gpu_name, gpu_value, gpu_price)

        rows.append([gpu_name, gpu_value, gpu_price])

print(f"총 수집 개수: {len(rows)}")

with open("passmark_highend_gpu.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["gpu_name", "score", "price_usd"])
    writer.writerows(rows)

print("CSV 저장 완료")
