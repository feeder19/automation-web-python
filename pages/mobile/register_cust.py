from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
from core.base_page import BasePage

class LoginPageMobile(BasePage):
    ### Locator Store Information ###
    menu_customer_button = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/txt_menu' and @text='New Customer']") 
    new_customer_regis = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/tvRegister']")
    outlate_name_field = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/tv_username']")
    outlate_phone_field = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/tv_password']")
    outlate_email_field = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
    contact_person_field = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
    choose_channel_button = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
    pick_one_channel = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/tvName' and @text='Modern Trade (MT)']")
    choose_cust_type = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
    pick_one_cust = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/tvName' and @text='Retailer Small']")
    price_list_type = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")
    pick_one_type_price = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/tvName']")
    next_button = (AppiumBy.XPATH,"//android.widget.Button[@resource-id='id.edot.ework:id/button_text']")

    ### Locator Location ###
    choose_address_type = (AppiumBy.XPATH,"	//android.widget.EditText[@resource-id='id.edot.ework:id/et_address_type']")
    pick_one_address = (AppiumBy.XPATH,"//android.widget.TextView[//android.widget.TextView[@resource-id='id.edot.ework:id/tvName' and @text='Delivery Address']")
    use_my_location = (AppiumBy.XPATH,"//android.widget.TextView[@resource-id='id.edot.ework:id/tv_use_my_location']")
    sub_district = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/et_sub_district']")
    pick_one_sub_district = (AppiumBy.XPATH,"//androidx.recyclerview.widget.RecyclerView[@resource-id='id.edot.ework:id/rv_locations']/android.widget.RelativeLayout[5]")
    postal_code = (AppiumBy.XPATH,"//android.widget.EditText[@resource-id='id.edot.ework:id/et_sub_district']")
    pick_one_postalcode = (AppiumBy.XPATH,"//androidx.recyclerview.widget.RecyclerView[@resource-id='id.edot.ework:id/rv_locations']/android.widget.RelativeLayout[1]")
    
    
    
    def new_regis(self, username, password):
        self.click(self.menu_customer_button)
        self.click(self.new_customer_regis)

        ##### Store Information Field  #####
        self.fill(self.company_id_field, "5049209")
        # self.fill(self.username_field, username)
        # self.fill(self.password_field, password)
    