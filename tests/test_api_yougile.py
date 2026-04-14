from Page.API_page import Api
import allure

@allure.feature("YouGile API")
def test_api():
    main = Api()
    
    main.get_project_list()
    main.create_project('For Test')
    main.get_board_list()
    main.create_board('Пример проекта', 'e32d6c34-2558-455c-a059-680879084f45')
    main.change_board("61aa2c43-04e1-4003-bf01-5302075fa13f", "Вторая доска")
