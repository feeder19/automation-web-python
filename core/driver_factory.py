import os
from selenium import webdriver as selenium_webdriver
from appium import webdriver as appium_webdriver
from appium.options.android import UiAutomator2Options


class DriverFactory:

    @staticmethod
    def create_driver(platform="web"):
        platform = platform.lower()

        #(Selenium)
        if platform == "web":
            options = selenium_webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            return selenium_webdriver.Chrome(options=options)

        #ANDROID (Appium)
        elif platform == "android":
            server = os.getenv("APPIUM_SERVER", "http://127.0.0.1:4723")
            options = UiAutomator2Options()
            options.platform_name = "Android"
            options.automation_name = "UiAutomator2"
            options.device_name = os.getenv("DEVICE_NAME", "My Android")
            options.udid = os.getenv("UDID", "adb-RRCT601DTQL-cj03ba._adb-tls-connect._tcp") 
            options.platform_version = os.getenv("ANDROID_VERSION", "15")
            options.app_package="id.edot.ework"
            options.app_activity="id.edot.onboarding.ui.splash.SplashScreenActivity"
            # options.app = os.getenv("APK_PATH", os.path.abspath("apps/id.edot.ework.apk"))
            options.new_command_timeout = 300
            options.auto_grant_permissions = True
            options.no_reset = False
            options.full_reset = False
            options.disable_window_animation = True
            options.ignore_hidden_api_policy_error = True
            options.print_page_source_on_find_failure = True
            options.unicode_keyboard = True
            options.reset_keyboard = True
            app_package = os.getenv("APP_PACKAGE")
            app_activity = os.getenv("APP_ACTIVITY")
            udid = os.getenv("UDID")
            if app_package:
                options.app_package = app_package
            if app_activity:
                options.app_activity = app_activity
            if udid:
                options.udid = udid
            driver = appium_webdriver.Remote(command_executor=server, options=options)
            return driver

        else:
            raise ValueError(f"Unsupported platform: {platform}")
