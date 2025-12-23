from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time



class LoginTest(unittest.TestCase):
    VALID_USERNAME = "admin"
    VALID_PASSWORD = "aaa"

    def setUp(self):
        # Thiết lập trình duyệt
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://practicetestautomation.com/practice-test-login/")# Thay thế bằng URL Đăng nhập thực tế
        self.wait = WebDriverWait(self.driver, 10)
    def test_01_successful_login(self):
        """Kiểm tra đăng nhập thành công với thông tin hợp lệ."""
        print("\n--- TEST CASE: Đăng nhập Thành công ---")

        # 1. Định vị và nhập Tên đăng nhập
        username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        username_field.send_keys(self.VALID_USERNAME)

        # 2. Định vị và nhập Mật khẩu
        password_field = self.driver.find_element(By.ID, "password")
        password_field.send_keys(self.VALID_PASSWORD)

        # 3. Định vị và nhấn nút Đăng nhập
        login_button = self.driver.find_element(By.ID, "submit")
        login_button.click()

        # 4. Xác minh (Assertion)
        # Chờ và kiểm tra URL sau khi đăng nhập (thường chuyển đến trang Dashboard)
        expected_url = "http://your-website.com/dashboard"
        self.wait.until(EC.url_to_be(expected_url))

        actual_url = self.driver.current_url
        self.assertEqual(actual_url, expected_url,
                         f"Đăng nhập thành công nhưng chuyển sai trang. Actual URL: {actual_url}")
        print("PASS: Đăng nhập thành công và chuyển đến trang Dashboard.")
