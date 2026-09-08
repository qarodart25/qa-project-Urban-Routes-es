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
    confirm_code_button = (By.XPATH, "//button[@type='submit' and text()='Confirmar']")
    payment_method_button = (By.CSS_SELECTOR, '.form .pp-button')
    add_credit_card_button = (By.XPATH, "//div[@class='pp-title' and text()='Agregar tarjeta']")
    credit_card_number = (By.ID, 'number')
    credit_card_code = (By.XPATH, "//div[contains(@class, 'card-code-input')]/input[@id='code']")
    confirm_credit_card_button = (By.XPATH, "//button[@type='submit' and text()='Agregar']")
    credit_card_assert = (By.XPATH, "(//*[contains(@class, 'checkmark')])[2]")
    #payment_close_button = (By.XPATH,"//button[@class='close-button section-close']")
    #payment_close_button = (By.CSS_SELECTOR,".modal .section.active button.section-close")
    payment_close_button = (By.CSS_SELECTOR,".payment-picker.open .modal button.close-button")
    comment_for_driver = (By.ID, 'comment')
    request_a_blanket = (By.CSS_SELECTOR, ".switch .switch-input + .slider")
    assert_blanket_requested = (By.CSS_SELECTOR, ".switch .switch-input")
    ice_cream_counter = (By.CSS_SELECTOR, ".counter .counter-value")
    ice_cream_plus_button = (By.CSS_SELECTOR, ".counter .counter-plus")
    confirm_taxi_button = (By.CSS_SELECTOR, "button.smart-button")
    confirm_taxi_message = (By.CSS_SELECTOR, "div.order-header-title")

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

    def get_payment_method_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_method_button)
        )

    def click_payment_method_button(self):
        self.get_payment_method_button().click()

    def get_add_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_credit_card_button)
        )

    def click_add_credit_card_button(self):
        self.get_add_credit_card_button().click()

    def set_credit_card_number(self, credit_card):
        self.wait.until(
            EC.visibility_of_element_located(self.credit_card_number)
        ).send_keys(credit_card)

    def get_credit_card_code(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.credit_card_code)
        )

    def set_credit_card_code(self, credit_card_cvv):
        self.get_credit_card_code().send_keys(credit_card_cvv)
        self.get_credit_card_code().send_keys(Keys.TAB)

    def get_confirm_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_credit_card_button)
        )

    def click_confirm_credit_card_button(self):
        self.get_confirm_credit_card_button().click()

    def is_card_checkmark_displayed(self) -> bool:
        try:
            # Espera hasta que el checkmark sea visible en la interfaz
            element = self.wait.until(
                EC.visibility_of_element_located(self.credit_card_assert)
            )
            return element.is_displayed()
        except:
            return False

    def get_payment_close_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_close_button)
        )

    def click_payment_close_button(self):
        self.get_payment_close_button().click()

    def set_comment_for_driver(self, comment):
        self.wait.until(
            EC.visibility_of_element_located(self.comment_for_driver)
        ).send_keys(comment)

    def get_blanket_switch(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_a_blanket)
        )

    def click_blanket_switch(self):
        self.get_blanket_switch().click()

    def is_blanket_switch_selected(self):
        checkbox = self.wait.until(
            EC.visibility_of_element_located(self.assert_blanket_requested)
        )
        assert (
            checkbox.is_selected()
        ), "El interruptor para solicitar la manta no está activado."

    def get_ice_cream_counter_plus(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ice_cream_plus_button)
        )

    def click_ice_cream_counter(self):
        self.get_ice_cream_counter_plus().click()

    def get_ice_cream_counter_value_assert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ice_cream_counter)
        ).text

    def get_confirm_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_taxi_button)
        )

    def click_confirm_taxi_button(self):
        self.get_confirm_taxi_button().click()

    def get_confirm_taxi_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.confirm_taxi_message)
        )

    def get_confirm_taxi_message_assert(self):
        message = self.get_confirm_taxi_message().text
        return message

