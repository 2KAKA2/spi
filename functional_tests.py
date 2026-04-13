import unittest

from selenium import webdriver


class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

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

        # 应用有一个输入框来输入待办事项
        # 他输入了“Buy flowers”
        # 他按下回车后，页面更新了
        # 待办事项中显示了“1: Buy flowers”

        # 他又输入了“Send a gift to Lisi”
        # 按下回车后页面再次更新，显示了两个事项

        # 他想知道网站是否会记住他的清单
        # 网站为他生成了一个唯一 URL

        # 他访问那个 URL，发现待办事项还在
        # 于是他知道这个网站会记住他的清单


if __name__ == "__main__":
    unittest.main(warnings="ignore")
