import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def check_for_row_in_list_table(self, row_text):
        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        self.assertIn(row_text, [row.text for row in rows])

    def test_can_start_a_todo_list(self):
        # 张三听说有一个在线待办事项的应用
        # 他去看了这个应用的首页
        self.browser.get("http://localhost:8000")

        # 他注意到网页标题里包含“To-Do”这个词
        self.assertIn(
            "To-Do",
            self.browser.title,
            f'Browser title was "{self.browser.title}"',
        )

        # 首页邀请他录入一个待办事项
        header_text = self.browser.find_element(By.TAG_NAME, "h1").text
        self.assertEqual("Your To-Do list", header_text)

        # 应用有一个输入框来输入待办事项
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        self.assertEqual(
            "Enter a to-do item",
            inputbox.get_attribute("placeholder"),
        )

        # 他输入了“Buy flowers”
        inputbox.send_keys("Buy flowers")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)

        # 他按下回车后，页面更新了
        # 待办事项中显示了“1: Buy flowers”
        self.check_for_row_in_list_table("1: Buy flowers")

        # 他又输入了“Send a gift to Lisi”
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        inputbox.send_keys("Send a gift to Lisi")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)

        # 按下回车后页面再次更新，显示了两个事项
        self.check_for_row_in_list_table("1: Buy flowers")
        self.check_for_row_in_list_table("2: Send a gift to Lisi")

        # 他想知道网站是否会记住他的清单
        # 网站为他生成了一个唯一 URL

        # 他访问那个 URL，发现待办事项还在
        # 于是他知道这个网站会记住他的清单


if __name__ == "__main__":
    unittest.main(warnings="ignore")
