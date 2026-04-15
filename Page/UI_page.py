from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class MainPage:
    def __init__(self, driver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Создать проект с названием {project_name}")
    def create_project(self, project_name: str = "Full") -> bool:
        """Создание нового проекта"""
        try:
            create_btn = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'svg[type="ui"]'))
            )
            create_btn.click()
            
            pull_project = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.min-w-0.text-primary'))
            )
            pull_project.click()
            
            name_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Введите название проекта…']"))
            )
            name_input.send_keys(project_name)
            
            add_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[text()='Добавить проект с задачами']"))
            )
            add_btn.click()
            
            go_to = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//*[text()='Пример проекта']"))
            )
            go_to.click()
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{project_name}')]")))
            return True
        except Exception as e:
            allure.attach(str(e), "Error", allure.attachment_type.TEXT)
            return False

    @allure.step("Создать колонку с названием {column_name}")
    def create_column(self, column_name: str = "fafa") -> bool:
        """Создание новой колонки"""
        try:
            create_column_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//*[text()='Создать колонку']"))
            )
            create_column_btn.click()
            
            name_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'textarea'))
            )
            name_input.send_keys(column_name)
            name_input.send_keys(Keys.ENTER)
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{column_name}')]")))
            return True
        except Exception as e:
            allure.attach(str(e), "Error", allure.attachment_type.TEXT)
            return False

    @allure.step("Создать задачу с названием {task_name}")
    def create_task(self, task_name: str = "тест задача") -> bool:
        """Создание новой задачи"""
        try:
            add_task = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//span[contains(@class, "whitespace-nowrap") and text()="Добавить задачу"]'))
            )
            add_task.click()
            
            text_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//textarea[@placeholder="Введите название задачи…"]'))
            )
            text_input.click()
            text_input.send_keys(task_name)
            text_input.send_keys(Keys.ENTER)
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, f'//span[contains(text(), "{task_name}")]')))
            return True
        except Exception as e:
            allure.attach(str(e), "Error", allure.attachment_type.TEXT)
            return False

    @allure.step("Удалить колонку с названием {column_name}")
    def delete_column(self, column_name: str = "fafa") -> bool:
        """Удаление колонки"""
        try:
            # Сначала убеждаемся, что колонка существует
            column = self.wait.until(
                EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{column_name}')]"))
            )
            
            # Находим кнопку меню колонки (рядом с названием)
            menu_btn = self.driver.find_element(By.XPATH, f"//*[contains(text(), '{column_name}')]/following::div[contains(@class, 'hint__cnt')][1]")
            self.driver.execute_script("arguments[0].click();", menu_btn)
            
            delete_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "group/menu-item")]//div[contains(@class, "text-error") and text()="Удалить"]'))
            )
            delete_btn.click()
            
            confirm_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "text-center")]//div[contains(@class, "text-left") and text()="Удалить"]'))
            )
            confirm_btn.click()
            
            self.wait.until(EC.invisibility_of_element_located((By.XPATH, f"//*[contains(text(), '{column_name}')]")))
            return True
        except Exception as e:
            allure.attach(str(e), "Error", allure.attachment_type.TEXT)
            return False

    @allure.step("Создать доску с названием {board_name}")
    def create_board(self, board_name: str = "Тестовая доска") -> bool:
        """Создание новой доски"""
        try:
            plus_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@data-testid="add-new-board"]'))
            )
            plus_btn.click()
            
            name_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//textarea[@placeholder="Название доски…"]'))
            )
            name_input.send_keys(board_name)
            name_input.send_keys(Keys.ENTER)
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{board_name}')]")))
            return True
        except Exception as e:
            allure.attach(str(e), "Error", allure.attachment_type.TEXT)
            return False
