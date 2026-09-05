from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from utils.retrieve_phone_code import retrieve_phone_code

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_assert = (By.CSS_SELECTOR, '.tcard.active .tcard-title')
    phone_number_button = (By.CSS_SELECTOR, '.form .np-button')
    phone_number = (By.ID, 'phone')
    send_phone_number_button = (By.CSS_SELECTOR, '.button.full')
    phone_number_assert = (By.CSS_SELECTOR, "div.np-button div.np-text")
    code = (By.ID, 'code')
    confirm_code_button = (By.XPATH, "//button[text()='Confirmar']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 5)

    def set_from(self, from_address):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_comfort_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_assert)
        )

    def get_pho_number_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_number_button)
        )

    def click_pho_number_button(self):
        self.get_pho_number_button().click()

    def set_phone_number(self, phone_num):
        self.wait.until(
            EC.visibility_of_element_located(self.phone_number)
        ).send_keys(phone_num)

    def get_confirm_phone_number(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.send_phone_number_button)
        )

    def click_confirm_phone_number(self):
        self.get_confirm_phone_number().click()

    def get_phone_code(self) -> str:
        #Obtiene el código llamando a la función auxiliar.
        return retrieve_phone_code(self.driver)

    def set_code(self):
        self.wait.until(
            EC.visibility_of_element_located(self.code)
        ).send_keys(self.get_phone_code())

    def get_code_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_code_button)
        )

    def click_code_button(self):
        self.get_code_button().click()

    def get_phone_number_assert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_number_assert)
        ).text