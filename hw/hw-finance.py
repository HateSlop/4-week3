from playwright.sync_api import sync_playwright

play = sync_playwright().start()
browser = play.chromium.launch(headless=False,args=["--start-maximized"])
page = browser.new_page(no_viewport=True)

page.goto("https://finance.naver.com/")
page.pause()

##################################################
#######         코드를 작성해주세요           #######
##################################################

page.get_by_role("link", name="시장지표").click()
page.pause()

page.get_by_role("link", name="미국 USD").first.click()
page.pause()

rate_info = page.locator(".today").first.inner_text()

result = " ".join(rate_info.split())

with open("hw-finance_result.txt", "w", encoding="utf-8") as fp:
    fp.write("=== 미국 USD 환율 정보 ===\n\n")
    fp.write(result + "\n")

browser.close()
play.stop()