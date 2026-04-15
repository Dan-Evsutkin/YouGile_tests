import pytest
import allure
from Page.auth_page import Auth
from Page.UI_page import MainPage

@allure.epic("YouGile")
@allure.feature("UI Тесты")
class TestYouGileUI:
    
    @allure.title("Тест UI-1: Авторизация в системе")
    @allure.story("Авторизация")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.ui
    def test_login(self, driver) -> None:
        """Тест успешной авторизации"""
        auth = Auth(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Выполнить авторизацию"):
            result = auth.send_login()
        
        with allure.step("Проверить, что авторизация прошла успешно"):
            assert result is True, "Authorization failed"
        
        with allure.step("Проверить, что открылась главная страница"):
            assert "yougile" in driver.current_url.lower(), "Not redirected to main page"
    
    @allure.title("Тест UI-2: Создание проекта")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_create_project(self, driver) -> None:
        """Тест создания проекта"""
        auth = Auth(driver)
        main = MainPage(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Авторизоваться"):
            assert auth.send_login(), "Authorization failed"
        
        project_name = f"Тестовый проект {pytest.random_id() if hasattr(pytest, 'random_id') else 'UI'}"
        
        with allure.step(f"Создать новый проект '{project_name}'"):
            result = main.create_project(project_name)
        
        with allure.step("Проверить, что проект создан"):
            assert result is True, f"Project '{project_name}' was not created"
    
    @allure.title("Тест UI-3: Создание колонки")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_create_column(self, driver) -> None:
        """Тест создания колонки"""
        auth = Auth(driver)
        main = MainPage(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Авторизоваться"):
            assert auth.send_login(), "Authorization failed"
        
        with allure.step("Перейти на страницу проекта 'Пример проекта'"):
            auth.go_to_example_project()
        
        column_name = f"Тестовая колонка {pytest.random_id() if hasattr(pytest, 'random_id') else 'UI'}"
        
        with allure.step(f"Создать колонку '{column_name}'"):
            result = main.create_column(column_name)
        
        with allure.step("Проверить, что колонка создана"):
            assert result is True, f"Column '{column_name}' creation failed"
    
    @allure.title("Тест UI-4: Создание задачи")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_create_task(self, driver) -> None:
        """Тест создания задачи"""
        auth = Auth(driver)
        main = MainPage(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Авторизоваться"):
            assert auth.send_login(), "Authorization failed"
        
        with allure.step("Перейти на страницу проекта 'Пример проекта'"):
            auth.go_to_example_project()
        
        task_name = f"Тестовая задача {pytest.random_id() if hasattr(pytest, 'random_id') else 'UI'}"
        
        with allure.step(f"Создать задачу '{task_name}'"):
            result = main.create_task(task_name)
        
        with allure.step("Проверить, что задача создана"):
            assert result is True, f"Task '{task_name}' creation failed"
    
    @allure.title("Тест UI-5: Создание доски")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_create_board(self, driver) -> None:
        """Тест создания доски"""
        auth = Auth(driver)
        main = MainPage(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Авторизоваться"):
            assert auth.send_login(), "Authorization failed"
        
        with allure.step("Перейти на страницу проекта 'Пример проекта'"):
            auth.go_to_example_project()
        
        board_name = f"Тестовая доска {pytest.random_id() if hasattr(pytest, 'random_id') else 'UI'}"
        
        with allure.step(f"Создать доску '{board_name}'"):
            result = main.create_board(board_name)
        
        with allure.step("Проверить, что доска создана"):
            assert result is True, f"Board '{board_name}' creation failed"
    
    @allure.title("Тест UI-6: Удаление колонки")
    @allure.story("Удаление объектов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_delete_column(self, driver) -> None:
        """Тест удаления колонки"""
        auth = Auth(driver)
        main = MainPage(driver)
        
        with allure.step("Перейти на страницу авторизации"):
            auth.go_to_login_page()
        
        with allure.step("Авторизоваться"):
            assert auth.send_login(), "Authorization failed"
        
        with allure.step("Перейти на страницу проекта 'Пример проекта'"):
            auth.go_to_example_project()
        
        column_name = f"Колонка для удаления {pytest.random_id() if hasattr(pytest, 'random_id') else 'UI'}"
        
        with allure.step(f"Создать колонку '{column_name}'"):
            main.create_column(column_name)
        
        with allure.step(f"Удалить колонку '{column_name}'"):
            result = main.delete_column(column_name)
        
        with allure.step("Проверить, что колонка удалена"):
            assert result is True, f"Column '{column_name}' deletion failed"
