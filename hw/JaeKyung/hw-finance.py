
from playwright.sync_api import sync_playwright

play = sync_playwright().start()
browser = play.chromium.launch(headless=False,args=["--start-maximized"])
page = browser.new_page(no_viewport=True)

page.goto("https://finance.naver.com/")
page.pause()

##################################################
#######         코드를 작성해주세요           #######
##################################################

target = page.locator("div.kospi_area.group_quot.quot_opn")
target.wait_for(state="visible")

kospi_text = target.inner_text()
print(kospi_text)

with open("hw-finance_result.txt", "w", encoding="utf-8") as f:
    f.write(kospi_text)

target.screenshot(path="hw-finance_result.png")

browser.close()
play.stop()