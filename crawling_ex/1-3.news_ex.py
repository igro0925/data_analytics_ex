from bs4 import BeautifulSoup as BS
import urllib.request as req
import datetime

# html 가져오기
url = "https://news.naver.com/section/100"
html = req.urlopen(url)

soup = BS(html, 'html.parser')

li_list = soup.select("ul.sa_list li.sa_item._SECTION_HEADLINE")
rows = []
for li in li_list:
    # 제목
    strong = li.select_one("strong.sa_text_strong")
    if not strong:
        continue
    title = strong.get_text(strip=True)

    # 신문사
    press_div = li.select_one("div.sa_text_press")
    if press_div:
        press_a = press_div.select_one("a")
        if press_a:
            press_name = press_a.get_text(strip=True)
        else:
            press_name = press_div.get_text(strip=True)
    else:
        press_name = ""

    # 썸네일 URL
    img_tag = li.select_one("div.sa_thumb img")
    thumb_url = ""
    if img_tag:
        thumb_url = img_tag.get("data-src") or img_tag.get("src") or ""

    rows.append([title, press_name, thumb_url])

import os, csv
base_path = "naver_news"
os.makedirs(base_path, exist_ok=True)  # 폴더 없으면 생성

now = datetime.datetime.now()
file_name = now.strftime("%Y-%m-%d-%H.csv")  # 예: 2025-11-17-13.csv
file_path = os.path.join(base_path, file_name)

# 엑셀에서 바로 열리도록 utf-8-sig 사용
with open(file_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    # 헤더
    writer.writerow(["헤드라인", "신문사", "썸네일URL"])
    # 데이터
    writer.writerows(rows)

print(f"CSV 저장 완료: {file_path}")






# file_path = "naver_news"


# import os 
# import csv
# os.makedirs(base_path, exist_ok=True)

# filename = datetime.datetime.now().strftime("%Y-%m-%d-%H") + ".csv"
# file_path = os.path.join(base_path, filename)

# # CSV 저장
# with open(f"{file_path}", "w", newline="", encoding="utf-8-sig") as f:
#     writer = csv.writer(f)
#     writer.writerow(["통화명", "매매기준율"])  # header
#     writer.writerows(title)




# # 헤드라인 신문사 썸네일url

# # 뉴스목록 (li태그) 추출하기 <- list

# # for 반복문


# # 파일 저장


