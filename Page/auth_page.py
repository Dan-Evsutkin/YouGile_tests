from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class Auth:
    def __init__(self, driver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Перейти на страницу авторизации")
    def go_to_login_page(self) -> None:
        """Переход на страницу авторизации"""
        self.driver.get('https://ru.yougile.com/team')

    @allure.step("Авторизация с email: {email}")
    def send_login(self, email: str = 'danevsutkin320@gmail.com', 
                   password: str = '3e.kwkKfHRVXAeb') -> bool:
        """Авторизация в системе"""
        try:
            email_input = self.driver.find_element(By.CSS_SELECTOR, 'input[type="email"]')
            email_input.send_keys(email)
            
            pass_input = self.driver.find_element(By.CSS_SELECTOR, 'input[type="password"]')
            pass_input.send_keys(password)
            
            login_btn = self.driver.find_element(By.CSS_SELECTOR, 'div.hint__cnt')
            login_btn.click()
            
            self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'svg[type="ui"]')))
            return True
        except Exception as e:
            allure.attach(str(e), "Login Error", allure.attachment_type.TEXT)
            return False

    @allure.step("Перейти на страницу проекта 'Пример проекта'")
    def go_to_example_project(self) -> None:
        """Переход на страницу примера проекта"""
        project_url = 'https://ru.yougile.com/team/8a5cc4542fb3/%D0%9F%D1%80%D0%B8%D0%BC%D0%B5%D1%80-%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%B0'
        self.driver.get(project_url)
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'body')))
