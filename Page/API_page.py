import requests
import allure
import config
from typing import Dict

@allure.epic("YouGile")
@allure.feature("API")
class Api:
    def __init__(self) -> None:
        """Инициализация API клиента"""
        self.url: str = config.BASE_URL
        self.headers: Dict[str, str] = config.HEADERS

    @allure.step("Получить список проектов")
    def get_project_list(self) -> requests.Response:
        """Метод позволяет получить список проектов"""
        response = requests.get(
            f"{self.url}/api-v2/projects",
            headers=self.headers
        )
        return response

    @allure.step("Создать проект с названием {name}")
    def create_project(self, name: str) -> requests.Response:
        """Метод позволяет создавать проект с заданным названием"""
        project = {'title': name}
        response = requests.post(
            f"{self.url}/api-v2/projects",
            json=project,
            headers=self.headers
        )
        return response

    @allure.step("Получить список досок")
    def get_board_list(self) -> requests.Response:
        """Метод позволяет получить список созданных досок"""
        response = requests.get(
            f"{self.url}/api-v2/boards",
            headers=self.headers
        )
        return response

    @allure.step("Создать доску с названием {name} в проекте с id {project_id}")
    def create_board(self, name: str, project_id: str) -> requests.Response:
        """Метод позволяет создать доску в проекте"""
        board = {
            'title': name,
            'projectId': project_id
        }
        response = requests.post(
            f"{self.url}/api-v2/boards",
            json=board,
            headers=self.headers
        )
        return response

    @allure.step("Изменить у доски с id {board_id} название на {name}")
    def change_board(self, board_id: str, name: str) -> requests.Response:
        """Метод позволяет изменить название доски"""
        board = {'title': name}
        response = requests.put(
            f"{self.url}/api-v2/boards/{board_id}",
            json=board,
            headers=self.headers
        )
        return response

    @allure.step("Получить проект по id {project_id}")
    def get_project_by_id(self, project_id: str) -> requests.Response:
        """Получить конкретный проект"""
        response = requests.get(
            f"{self.url}/api-v2/projects/{project_id}",
            headers=self.headers
        )
        return response

    @allure.step("Удалить проект с id {project_id}")
    def delete_project(self, project_id: str) -> requests.Response:
        """Удалить проект"""
        response = requests.delete(
            f"{self.url}/api-v2/projects/{project_id}",
            headers=self.headers
        )
        return response
