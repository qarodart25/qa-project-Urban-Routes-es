from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome(desired_capabilities=capabilities)

    def test_set_route(self):
        # Abre la página de la aplicación de prueba
        self.driver.get(data.urban_routes_url)

        # Se crea un objeto de la clase de página Urban Routes
        routes_page = UrbanRoutesPage(self.driver)

        # Se pasan las direcciones del viaje
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        #assert routes_page.get_from() == address_from
        #assert routes_page.get_to() == address_to

        # Se crea un objeto de la clase de la sección picker type
        # Valores habilitados por default: Flash y taxi (icono)
        picker_page = UrbanRoutesPickerPage(self.driver)

        # Se solicita un taxi
        picker_page.wait_for_load_picker()
        picker_page.click_request_taxi_button()
