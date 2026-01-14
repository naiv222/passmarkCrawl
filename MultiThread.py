import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://www.cpubenchmark.net/multithread/page{}"
MAX_PAGE = 7

rows = []

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for page in range(1, MAX_PAGE + 1):
    url = BASE_URL.format(page)
    print(f"[페이지 수집 중] {url}")

    res = requests.get(url, headers=headers, timeout=10)
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "lxml")

    cpuup = soup.find("div", class_="chart_body")
    cpubodys = cpuup.find("ul").find_all("li")

    for cpubody in cpubodys:
        cpu_details = cpubody.find_all("a")

        for cpu_detail in cpu_details:
            name_tag = cpu_detail.find("span", class_="prdname")
            score_tag = cpu_detail.find("span", class_="count")
            price_tag = cpu_detail.find("span", class_="price-neww")

            if not name_tag or not score_tag:
                continue

            cpu_name = name_tag.get_text(strip=True)
            cpu_value = score_tag.get_text(strip=True).replace(",", "")
            cpu_price = price_tag.get_text(strip=True) if price_tag else ""

            print(cpu_name, cpu_value, cpu_price)

            rows.append([cpu_name, cpu_value, cpu_price])

    time.sleep(0.5)

print(f"총 수집 개수: {len(rows)}")

with open("passmark_multi.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["cpu_name", "score", "price_usd"])
    writer.writerows(rows)

print("CSV 저장 완료")

