from bs4 import BeautifulSoup as BS
import urllib.request as req
import datetime

# html request 
url = "https://finance.naver.com/marketindex/"
html = req.urlopen(url)

# html 파싱하기
soup = BS(html, 'html.parser')

# 원하는 데이터 추출하기 --- 
#"div.head_info > span.value" : 자식표시 바로 밑에
#"div.head_info span.value" : 자손 바로 밑에 아닐수도

price = soup.select_one("div.head_info > span.value").string
print("usd/krw", price)

# , 제거하기 (숫자 단위)
price = price.replace(',','')
print("usd/krw", price)

# 현시각 도출
t = datetime.datetime.today()
print("date : ",t)

# 저장할 파일 이름 구하기
base_path = 'dollar_data'

import os 
os.makedirs(base_path,exist_ok=True)

# date, 시간 포맷
getdate = t.strftime("%Y-%m-%d-%H")

# 파일 저장하기
fname = f"{base_path}/{getdate}.csv"
with open(fname, "a", encoding="utf-8") as f:
    f.write(getdate + "," + price + "\n")

# 환율 계산기
# 사용자로부터 원화 입력 -> 달러로 변환
won = input("원화를 입력하세요 : %{price}원-> ")
won  = int(won)
type(price)

dollar = won / float(price)
print(f"${won}원은 ${dollar:.2f}달러입니다.")


