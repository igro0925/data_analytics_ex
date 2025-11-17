from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time # 셀레니움 실행 시 기다려야하는 시간들이 있음
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 서비스 객체 생성
service = Service(ChromeDriverManager().install())
chrome = webdriver.Chrome(service=service)
chrome.get("http://naver.com")  # page를 가져옴

# 일정 시간 후 종료
time.sleep()   # 5 sec

WebDriverWait(chrome, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR,"input[name=query]"))
    )

chrome.close()