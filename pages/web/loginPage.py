from selenium.webdriver.common.by import By
from core.base_page import BasePage

class LoginPage(BasePage):

    EMAIL_OR_USERNAME = (By.XPATH ,"//button[normalize-space()='Use Email or Username']")
    EMAIL_FIELD = (By.XPATH, "//input[@name='username']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='password']")
    LOGIN_BUTTON = (By.XPATH, "//div[@class='block']/following-sibling::button[1]")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")

    def login(self, email, password):
        self.click(self.EMAIL_OR_USERNAME)
        self.fill(self.EMAIL_FIELD, email)
        self.click(self.LOGIN_BUTTON)
        

        self.fill(self.PASSWORD_FIELD, password)
        self.click(self.SUBMIT_BUTTON)
        self.wait_for_page_load()
