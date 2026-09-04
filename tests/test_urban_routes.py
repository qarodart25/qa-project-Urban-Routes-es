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

        # Se crea un objeto de la clase de la sección picker type
        # Valores habilitados por default: Flash y taxi (icono)
        #picker_page = UrbanRoutesPickerPage(self.driver)

        # Se solicita un taxi
        #picker_page.wait_for_load_picker()
        #picker_page.click_request_taxi_button()

    def teardown_method(self):
        self.driver.quit()