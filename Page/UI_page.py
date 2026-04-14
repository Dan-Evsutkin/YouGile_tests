from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import allure

class MainPage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Создать проект")
    def creat_project(self):
        creat_project = self.driver.find_element(By.CSS_SELECTOR, 'svg[type="ui"]')
        creat_project.click()
        pull_project = self.driver.find_element(By.CSS_SELECTOR, 'div.min-w-0.text-primary')
        pull_project.click()
        name_poject = self.driver.find_element(By.XPATH, "//input[@placeholder='Введите название проекта…']")
        name_poject.send_keys('Full')
        self.driver.implicitly_wait(10)
        button = self.driver.find_element(By.XPATH, "//div[text()='Добавить проект с задачами']")
        button.click()
        go_to_fa = self.driver.find_element(By.XPATH, "//*[text()='Пример проекта']")
        go_to_fa.click()

    @allure.step("Создать колонку")
    def creat_colum(self):
        create_column = self.driver.find_element(By.XPATH, "//*[text()='Создать колонку']")
        create_column.click()
        pull_name_colum = self.driver.find_element(By.CSS_SELECTOR, 'textarea')
        pull_name_colum.send_keys('fafa')
        pull_name_colum.send_keys(Keys.ENTER)

    @allure.step("Создать задачу")
    def creat_vosk(self):
        vosk = self.driver.find_element(By.XPATH, '//span[contains(@class, "whitespace-nowrap") and text()="Добавить задачу"]')
        vosk.click()
        text = self.driver.find_element(By.XPATH, '//textarea[@placeholder="Введите название задачи…"]')
        text.click()
        text.send_keys('тест задача')
        text.send_keys(Keys.ENTER)
        bt = self.driver.find_element(By.XPATH, '//span[contains(@class, "break-words") and contains(text(), "fafa")]/following-sibling::div[contains(@class, "hint__cnt")]')
        bt.click()

    @allure.step("Удалить колонку")
    def delete_colum(self):
        the_point = self.driver.find_element(By.CSS_SELECTOR, 'div.hint__cnt.relative.w-24.h-24.cursor-pointer.text-secondary')
        self.driver.execute_script("arguments[0].click();", the_point)
        bt_delete = self.driver.find_element(By.XPATH, '//div[contains(@class, "group/menu-item")]//div[contains(@class, "text-error") and contains(@class, "text-no-wrap") and text()="Удалить"]')
        bt_delete.click()
        delete = self.driver.find_element(By.XPATH, '//div[contains(@class, "text-center")]//div[contains(@class, "text-left") and text()="Удалить"]')
        delete.click()

    @allure.step("Создать доску с названием")
    def creat_board(self):
        plus = self.driver.find_element(By.XPATH, '//div[@data-testid="add-new-board"]')
        plus.click()
        board_name = self.driver.find_element(By.XPATH, '//textarea[@placeholder="Название доски…"]')
        board_name.send_keys('Тестовая доска')
        board_name.send_keys(Keys.ENTER)
