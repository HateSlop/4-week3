#pick locator도 활용..
from playwright.sync_api import sync_playwright

play = sync_playwright().start()
browser = play.chromium.launch(headless=False,args=["--start-maximized"])
page = browser.new_page(no_viewport=True)

###--------------------------------------------------### browser와 page
page.goto("https://finance.naver.com/")
page.pause()

###--------------------------------------------------### url로 이동
page.get_by_role("link", name="국내증시").click()
page.get_by_role("link", name="시가총액").first.click()
page.pause()

###--------------------------------------------------### 클릭 두번
print(page.locator("table").nth(1).locator("thead > tr > th").all_inner_texts())
page.pause()
print(page.locator("table").nth(1).locator("tbody > tr").nth(1).locator("td").all_inner_texts())
page.pause()

###--------------------------------------------------###
tag_table = page.locator("table").nth(1)
tag_header = tag_table.locator("thead > tr > th").all_inner_texts()

tag_body = []
for tag_tr in tag_table.locator("tbody > tr").all():
    tag_td = tag_tr.locator("td").all_inner_texts()
    tag_body.append(tag_td)
    print(tag_td)

page.pause()

samsung_data = {}

for tag_tr in tag_table.locator("tbody > tr").all():
    name = tag_tr.locator("td").nth(1).inner_text()

    if "삼성전자" in name:
        price = tag_tr.locator("td").nth(2).inner_text()
        change = tag_tr.locator("td").nth(3).inner_text()
        percent = tag_tr.locator("td").nth(4).inner_text()

        samsung_data = {
            "name": name,
            "price": price,
            "change": change,
            "percent": percent
        }

        print("삼성전자 데이터:", samsung_data)
        break

import json
dumped = json.dumps({
    "header" : tag_header,
    "body": tag_body,
    "samsung": samsung_data
}, indent=2, ensure_ascii=False)

with open("page_1.json","w",encoding="utf-8") as fp:
    fp.write(dumped)
    pass