from playwright.sync_api import sync_playwright

play = sync_playwright().start()
browser = play.chromium.launch(headless=False, args=["--start-maximized"])
page = browser.new_page(no_viewport=True)

page.goto("https://finance.naver.com/")

# page.pause()는 코드가 중간에 멈추게 하므로, 실제 추출할 때는 주석 처리하거나 지워주세요.
# page.pause() 

##################################################
#######         코드를 작성해주세요           #######
##################################################

# 1. 요소가 화면에 나타날 때까지 잠시 대기 (안정성을 위해 추가)
page.wait_for_selector("#nxt_topItems1 > tr:nth-child(1) > th > a")

# 2. 선택자를 이용해 '삼성전자' 텍스트가 있는 요소 찾기 및 텍스트 추출
stock_name = page.locator("#nxt_topItems1 > tr:nth-child(1) > th > a").inner_text()

# 3. 추출한 결과물 출력하기
print(f"첫 번째 TOP 종목: {stock_name}")

# 4. 메모리 누수를 막기 위해 브라우저와 playwright 객체 종료
browser.close()
play.stop()
