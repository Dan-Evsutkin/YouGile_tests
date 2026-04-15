import pytest
import allure
from Page.API_page import Api

@allure.epic("YouGile")
@allure.feature("API Тесты")
class TestYouGileAPI:
    
    @allure.title("Тест 1: Получение списка проектов")
    @allure.story("Получение данных")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_get_projects_list(self, api_client: Api) -> None:
        """Тест получения списка проектов"""
        with allure.step("Отправить запрос на получение списка проектов"):
            response = api_client.get_project_list()
        
        with allure.step("Проверить статус-код ответа"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Проверить, что ответ содержит список проектов"):
            data = response.json()
            assert "content" in data, "Response should contain 'content' field"
            assert isinstance(data["content"], list), "Projects should be a list"
    
    @allure.title("Тест 2: Создание нового проекта")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    def test_create_project(self, api_client: Api) -> None:
        """Тест создания проекта"""
        project_name = "Test API Project"
        
        with allure.step(f"Создать проект с названием '{project_name}'"):
            response = api_client.create_project(project_name)
        
        with allure.step("Проверить статус-код создания"):
            assert response.status_code in [200, 201], f"Expected 200/201, got {response.status_code}"
        
        with allure.step("Проверить, что проект создан"):
            data = response.json()
            assert "id" in data, "Response should contain project id"
            
        with allure.step("Сохранить ID проекта для последующих тестов"):
            if "id" in data:
                pytest.created_project_id = data["id"]
    
    @allure.title("Тест 3: Получение списка досок")
    @allure.story("Получение данных")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_boards_list(self, api_client: Api) -> None:
        """Тест получения списка досок"""
        with allure.step("Отправить запрос на получение списка досок"):
            response = api_client.get_board_list()
        
        with allure.step("Проверить статус-код ответа"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Проверить структуру ответа"):
            data = response.json()
            assert "content" in data, "Response should contain 'content' field"
    
    @allure.title("Тест 4: Создание доски в проекте")
    @allure.story("Создание объектов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_create_board(self, api_client: Api) -> None:
        """Тест создания доски"""
        board_name = "Test API Board"
        
        with allure.step("Получить список проектов для получения project_id"):
            projects_response = api_client.get_project_list()
            assert projects_response.status_code == 200
            projects_data = projects_response.json()
            
            if not projects_data.get("content"):
                pytest.skip("No projects available to create board")
            
            project_id = projects_data["content"][0]["id"]
        
        with allure.step(f"Создать доску '{board_name}' в проекте {project_id}"):
            response = api_client.create_board(board_name, project_id)
        
        with allure.step("Проверить успешность создания"):
            assert response.status_code in [200, 201], f"Expected 200/201, got {response.status_code}"
        
        with allure.step("Проверить данные созданной доски"):
            data = response.json()
            assert "id" in data, "Response should contain board id"
    
    @allure.title("Тест 5: Изменение названия доски")
    @allure.story("Обновление объектов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_change_board_name(self, api_client: Api) -> None:
        """Тест изменения названия доски"""
        new_name = "Updated Board Name API Test"
        
        with allure.step("Получить список досок"):
            boards_response = api_client.get_board_list()
            assert boards_response.status_code == 200
        
        boards_data = boards_response.json()
        if not boards_data.get("content"):
            pytest.skip("No boards available to update")
        
        board_id = boards_data["content"][0]["id"]
        original_name = boards_data["content"][0].get("title", "")
        
        with allure.step(f"Изменить название доски {board_id} на '{new_name}'"):
            response = api_client.change_board(board_id, new_name)
        
        with allure.step("Проверить успешность обновления"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Вернуть исходное название доски"):
            api_client.change_board(board_id, original_name)
    
    @allure.title("Тест 6: Получение проекта по ID")
    @allure.story("Получение данных")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_project_by_id(self, api_client: Api) -> None:
        """Тест получения конкретного проекта по ID"""
        with allure.step("Получить список проектов"):
            projects_response = api_client.get_project_list()
            assert projects_response.status_code == 200
            projects_data = projects_response.json()
            
            if not projects_data.get("content"):
                pytest.skip("No projects available")
            
            project_id = projects_data["content"][0]["id"]
        
        with allure.step(f"Получить проект с ID {project_id}"):
            response = api_client.get_project_by_id(project_id)
        
        with allure.step("Проверить успешность получения"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Проверить данные проекта"):
            data = response.json()
            assert data.get("id") == project_id, "Project ID mismatch"
