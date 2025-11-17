
from bs4 import BeautifulSoup as BS
import urllib.request as req
import datetime

# html 가져오기
url = "https://finance.naver.com/marketindex/exchangeList.naver"
html = req.urlopen(url)

# html 파싱하기
soup = BS(html, 'html.parser')
# print(soup)
# print(soup.prettify())

# tobdy tr td-1, td-2
# print(soup.select("tbody > tr")[0].select_one("td").get_text().strip())

trs = soup.select("tbody > tr")
exchange_list = []
for tr in trs:
    # 하나의 통화 list로 저장
    title = tr.select_one("td.tit").get_text().strip()
    sale = tr.select_one("td.sale").get_text().strip()

    exchange_list.append([title, sale])
    
    # print(f"{title} - {sale}")
    # print("-"*30)
    # list에 저장
print(exchange_list)

# # 파일에 저장하기
# base_path = "exchange_data"

# import os 
# import csv
# os.makedirs(base_path, exist_ok=True)

# # 파일 이름 (날짜 포함)
# filename = datetime.datetime.now().strftime("%Y-%m-%d") + "_exchange.csv"
# file_path = os.path.join(base_path, filename)

# # CSV 저장
# with open(file_path, "w", newline="", encoding="utf-8-sig") as f:
#     writer = csv.writer(f)
#     writer.writerow(["통화명", "매매기준율"])  # header
#     writer.writerows(exchange_list)
