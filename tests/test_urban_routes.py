from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.urban_routes_page import UrbanRoutesPage

class TestUrbanRoutes:

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        # Abre la página de la aplicación de prueba
        self.driver.get(data.urban_routes_url)
        # Se crea un objeto de la clase de página Urban Routes
        self.routes_page = UrbanRoutesPage(self.driver)


    def test_1_set_route(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()

        comfort_tariff = self.routes_page.get_comfort_assert().text
        assert comfort_tariff == data.tariff_type

    def test_3_add_phone_number(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        assert self.routes_page.get_phone_number_assert() == data.phone_number

    def test_4_add_credit_card(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        # Se abre ventana para agregar método de pago
        self.routes_page.click_payment_method_button()
        # Se abre ventana para agregar tarjeta de credito y se agrega tarjeta (con CVV)
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_credit_card_number(data.card_number)
        self.routes_page.set_credit_card_code(data.card_code)
        self.routes_page.click_confirm_credit_card_button()
        assert self.routes_page.is_card_checkmark_displayed()

    def test_5_add_comment_for_driver(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        # Se abre ventana para agregar método de pago
        self.routes_page.click_payment_method_button()
        # Se abre ventana para agregar tarjeta de credito y se agrega tarjeta (con CVV)
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_credit_card_number(data.card_number)
        self.routes_page.set_credit_card_code(data.card_code)
        self.routes_page.click_confirm_credit_card_button()
        # Cerramos ventana de pagos
        self.routes_page.click_payment_close_button()
        # Agregamos comentario al conductor
        self.routes_page.set_comment_for_driver(data.message_for_driver)

    def test_6_request_blanket(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        # Se abre ventana para agregar método de pago
        self.routes_page.click_payment_method_button()
        # Se abre ventana para agregar tarjeta de credito y se agrega tarjeta (con CVV)
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_credit_card_number(data.card_number)
        self.routes_page.set_credit_card_code(data.card_code)
        self.routes_page.click_confirm_credit_card_button()
        # Cerramos ventana de pagos
        self.routes_page.click_payment_close_button()
        # Agregamos comentario al conductor
        self.routes_page.set_comment_for_driver(data.message_for_driver)
        # Solicitamos una manta
        self.routes_page.click_blanket_switch()
        #assert self.routes_page.is_blanket_switch_selected() (Pendiente la validacion)

    def test_7_request_ice_cream(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        # Se abre ventana para agregar método de pago
        self.routes_page.click_payment_method_button()
        # Se abre ventana para agregar tarjeta de credito y se agrega tarjeta (con CVV)
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_credit_card_number(data.card_number)
        self.routes_page.set_credit_card_code(data.card_code)
        self.routes_page.click_confirm_credit_card_button()
        # Cerramos ventana de pagos
        self.routes_page.click_payment_close_button()
        # Agregamos comentario al conductor
        self.routes_page.set_comment_for_driver(data.message_for_driver)
        # Solicitamos una manta
        self.routes_page.click_blanket_switch()
        # Solicitamos 2 helados
        for i in range(2):
            self.routes_page.click_ice_cream_counter()

        assert self.routes_page.get_ice_cream_counter_value_assert() == data.ice_cream_number

    def test_8_confirm_taxi(self):
        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        # Se solicita un taxi
        self.routes_page.click_request_taxi_button()
        # Se selecciona la tarifa Comfort
        self.routes_page.click_comfort_icon()
        # Se abre ventana para agregar telefono
        self.routes_page.click_pho_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_confirm_phone_number()
        # Verificamos codigo
        self.routes_page.set_code()
        self.routes_page.click_code_button()
        # Se abre ventana para agregar método de pago
        self.routes_page.click_payment_method_button()
        # Se abre ventana para agregar tarjeta de credito y se agrega tarjeta (con CVV)
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_credit_card_number(data.card_number)
        self.routes_page.set_credit_card_code(data.card_code)
        self.routes_page.click_confirm_credit_card_button()
        # Cerramos ventana de pagos
        self.routes_page.click_payment_close_button()
        # Agregamos comentario al conductor
        self.routes_page.set_comment_for_driver(data.message_for_driver)
        # Solicitamos una manta
        self.routes_page.click_blanket_switch()
        # Solicitamos 2 helados
        for i in range(2):
            self.routes_page.click_ice_cream_counter()

        # Confirmamos el taxi y validamos el mensaje 'Buscar automóvil'
        self.routes_page.click_confirm_taxi_button()
        assert self.routes_page.get_confirm_taxi_message_assert() == data.search_taxi_message

    def teardown_method(self):
        self.driver.quit()