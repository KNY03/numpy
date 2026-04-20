from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import csv
import time

# 검색어 입력
keyword = input("검색 키워드 입력 : ")

# 저장할 파일 이름 만들기
filename = "naver_" + keyword + ".csv"

# 크롬 실행
driver = webdriver.Chrome()

try:
    # 네이버 메인 페이지 열기
    driver.get("https://www.naver.com")
    time.sleep(2)

    # 검색창 찾기
    search_box = driver.find_element(By.NAME, "query")

    # 검색어 입력
    search_box.send_keys(keyword)
    search_box.send_keys(Keys.ENTER)
    time.sleep(2)

    # 블로그 탭 클릭
    blog_tab = driver.find_element(By.LINK_TEXT, "블로그")
    blog_tab.click()
    time.sleep(3)

    # 블로그 글 링크들 가져오기
    links = driver.find_elements(By.TAG_NAME, "a")

    result = []
    visited = []

    for link in links:
        title = link.text
        url = link.get_attribute("href")

        if url != None:
            if "blog.naver.com" in url or "m.blog.naver.com" in url:
                if title != "":
                    if url not in visited:
                        visited.append(url)
                        result.append([title, url])

        if len(result) == 10:
            break

    # 결과가 없을 때
    if len(result) == 0:
        print("검색 결과를 찾지 못했습니다.")

    else:
        # CSV 파일 저장
        f = open(filename, "w", newline="", encoding="utf-8-sig")
        writer = csv.writer(f)

        writer.writerow(["제목", "링크"])

        for item in result:
            print("제목 :", item[0])
            print("링크 :", item[1])
            print("--------------------------")
            writer.writerow(item)

        f.close()
        print("CSV 파일 저장 완료 :", filename)

except Exception as e:
    print("오류 발생 :", e)

finally:
    driver.quit()