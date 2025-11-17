# 1. 라이브러리 로딩
from bs4 import BeautifulSoup as BS
import urllib.request as req
import os 
import datetime
import csv

# 2. html 문서 가져오기
# url = "https://news.naver.com/section/100"
# url = "https://news.naver.com/section/101" ~
url = "https://news.naver.com/section/105"

def one_page_scraper(url):
    html = req.urlopen(url)
    # 3. html 파싱하기
    soup = BS(html, 'html.parser')
    # print(soup)

    # 4. 뉴스 목록 (li태그) 추출하기 <- list
    # 반복되는 패턴을 찾아서 셀렉터로 지정
    # ul.sa_list > li
    lis = soup.select("ul.sa_list > li")
    # print(len(lis))
    news_lists = []
    for li in lis:
        title = li.select_one("strong.sa_text_strong").get_text().strip()
        press = li.select_one("div.sa_text_press").get_text().strip()
        img_url = li.select_one("img")
        # print(img_url)
        if img_url:
            img_url = img_url.get("src") or img_url.get("data-src")
            img_url = img_url.split("?")[0]
        else:
            img_url = "이미지 없음"
        # print(f"{title}, {press}, {img_url}")
        
        # 하나의 뉴스 정보를 전체목록 리스트에 추가
        news_lists.append([title, press, img_url])
    return news_lists
    # print(news_lists)

# url = "https://news.naver.com/section/100"
# url = "https://news.naver.com/section/101" ~
url = "https://news.naver.com/section/105"

for num in range(100, 105 + 1):
    url = f"https://news.naver.com/section/{num}"
    one_page_scraper(url)
    
print(news_lists)

# 6. 리스트 -> 파일에 저장

# 폴더 및 
folder = "naver_news"
filename = datetime.datetime.now().strftime("%Y-%m-%d-%H") + ".csv"
file_path = os.path.join(folder, filename)

# 폴더 자동생성
os.makedirs(folder, exist_ok=True)

# CSV 저장
with open(f"{file_path}", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["헤드라인", "신문사", "Image URL"])  # header
    writer.writerows(news_lists)

print("CSV 저장 완료 : ", file_path)