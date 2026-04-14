from selenium.webdriver.common.by import By

class Auth:
    def __init__(self,driver):
        self.driver = driver
        self.driver.get('https://ru.yougile.com/team')

    def send_login(self):
        email = self.driver.find_element(By.CSS_SELECTOR, 'input[type="email"]')
        email.send_keys('danevsutkin320@gmail.com')

        passw = self.driver.find_element(By.CSS_SELECTOR, 'input[type="password"]')
        passw.send_keys('3e.kwkKfHRVXAeb')

        btt = self.driver.find_element(By.CSS_SELECTOR, 'div.hint__cnt')
        btt.click()