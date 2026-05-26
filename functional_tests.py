import os
import time

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class NewVisitorTest(StaticLiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()
        staging_server = os.environ.get("STAGING_SERVER") or os.environ.get("REAL_SERVER")
        if staging_server:
            self.server_url = (
                staging_server
                if staging_server.startswith("http")
                else f"http://{staging_server}"
            )
        else:
            self.server_url = self.live_server_url

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def check_for_row_in_list_table(self, row_text):
        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        self.assertIn(row_text, [row.text for row in rows])

    def get_item_input_box(self):
        return self.browser.find_element(By.ID, "id_new_item")

    def test_can_start_a_todo_list(self):
        self.browser.get(self.server_url)
        self.assertIn("To-Do", self.browser.title)

        header_text = self.browser.find_element(By.TAG_NAME, "h1").text
        self.assertEqual("Start a new To-Do list", header_text)

        inputbox = self.get_item_input_box()
        self.assertEqual("Enter a to-do item", inputbox.get_attribute("placeholder"))
        inputbox.send_keys("Buy flowers")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)
        self.check_for_row_in_list_table("1: Buy flowers")

        inputbox = self.get_item_input_box()
        inputbox.send_keys("Send a gift to Lisi")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)
        self.check_for_row_in_list_table("1: Buy flowers")
        self.check_for_row_in_list_table("2: Send a gift to Lisi")

    def test_multiple_users_can_start_lists_at_different_urls(self):
        self.browser.get(self.server_url)
        inputbox = self.get_item_input_box()
        inputbox.send_keys("Buy flowers")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)
        self.check_for_row_in_list_table("1: Buy flowers")

        zhangsan_list_url = self.browser.current_url
        self.assertRegex(zhangsan_list_url, "/lists/.+")

        self.browser.quit()
        self.browser = webdriver.Chrome()

        self.browser.get(self.server_url)
        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertNotIn("Buy flowers", page_text)

        inputbox = self.get_item_input_box()
        inputbox.send_keys("Buy milk")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)
        self.check_for_row_in_list_table("1: Buy milk")

        wangwu_list_url = self.browser.current_url
        self.assertRegex(wangwu_list_url, "/lists/.+")
        self.assertNotEqual(wangwu_list_url, zhangsan_list_url)

        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertNotIn("Buy flowers", page_text)
        self.assertIn("Buy milk", page_text)

    def test_layout_and_styling(self):
        self.browser.set_window_size(1024, 768)

        self.browser.get(self.server_url)
        inputbox = self.get_item_input_box()
        self.assertAlmostEqual(
            inputbox.location["x"] + inputbox.size["width"] / 2,
            512,
            delta=10,
        )

        inputbox.send_keys("testing")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)

        inputbox = self.get_item_input_box()
        self.assertAlmostEqual(
            inputbox.location["x"] + inputbox.size["width"] / 2,
            512,
            delta=10,
        )
