from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
from core.base_page import BasePage

class LoginPageMobile(BasePage):
    # username_field = (AppiumBy.ACCESSIBILITY_ID, "username_input")
    company_id_field = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/tv_company_id']")
    username_field = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/tv_username']")
    password_field = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/tv_password']")
    login_button = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
   
    def login(self, username, password):
        self.fill(self.company_id_field, "5049209")
        self.fill(self.username_field, username)
        self.fill(self.password_field, password)
        self.click(self.login_button)
