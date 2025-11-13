from pages.web.loginPage import LoginPage

class LoginFlow:

    def __init__(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)

    def perform_login(self, email, password):
        self.login_page.go_to("https://esuite.edot.id")
        self.login_page.login(email, password)
