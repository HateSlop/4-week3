
from playwright.sync_api import sync_playwright

play = sync_playwright().start()
browser = play.chromium.launch(headless=False,args=["--start-maximized"])
page = browser.new_page(no_viewport=True)

page.goto("https://finance.naver.com/")
page.pause()

##################################################
#######         코드를 작성해주세요           #######
##################################################

page.get_by_role("link", name="국내증시").click()
page.get_by_role("link", name="ETF").click()
page.get_by_role("link", name="국내 시장지수").click()
page.pause()

rows = page.locator("#etfItemTable > tr").all()

tag_body=[]

for row in rows:
    #국내 시장지수의 종목명 & 현재가 데이터만 추출할거임......
    name_tag=row.locator("td.ctg")
    price_now_tag=row.locator("td.number").first

    if name_tag.count() > 0 and price_now_tag.count() > 0:
        name=name_tag.inner_text().strip()
        price_now=price_now_tag.inner_text().strip()

        tag_body.append([name, price_now])
        print(f"종목명 : {name}, 현재가 : {price_now}")
    else:
        continue


import json
tag_header = ["종목명", "현재가"]
dumped = json.dumps({"header": tag_header, "body": tag_body}, indent=2, ensure_ascii=False)

with open("hw_finance.json", "w", encoding="utf-8") as fp:
    fp.write(dumped)
    pass
