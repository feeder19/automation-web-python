from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.action = ActionChains(self.driver)
    def go_to(self, url):
        self.driver.get(url)
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_page_load(self, timeout=15):
        """Wait until document.readyState == 'complete'."""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except TimeoutException:
            print("⚠️ Page did not fully load in time")

    # Click
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # Fill input field
    def fill(self, locator, text):
        el = self.wait_for_element_visible(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.wait_for_element_visible(locator).text

    def get_attribute(self, locator, attribute):
        return self.wait_for_element_visible(locator).get_attribute(attribute)

    def is_visible(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except NoSuchElementException:
            return False

    def is_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    def wait_until_disappear(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until_not(EC.presence_of_element_located(locator))

    def press_enter(self, locator):
        self.wait_for_element_visible(locator).send_keys(Keys.ENTER)

    def scroll_to_element(self, locator):
        el = self.wait_for_element_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def select_by_text(self, locator, text):
        Select(self.wait_for_element_visible(locator)).select_by_visible_text(text)

    def hover(self, locator):
        el = self.wait_for_element_visible(locator)
        self.action.move_to_element(el).perform()

    def double_click(self, locator):
        el = self.wait_for_element_visible(locator)
        self.action.double_click(el).perform()

    def right_click(self, locator):
        el = self.wait_for_element_visible(locator)
        self.action.context_click(el).perform()

    def switch_to_frame(self, locator):
        frame = self.wait_for_element_visible(locator)
        self.driver.switch_to.frame(frame)

    def accept_alert(self):
        try:
            alert = self.wait.until(EC.alert_is_present())
            alert.accept()
        except TimeoutException:
            print("❌ No alert appeared")


    def take_screenshot(self, name="screenshot.png"):
        self.driver.save_screenshot(name)
        print(f" Screenshot saved: {name}")

