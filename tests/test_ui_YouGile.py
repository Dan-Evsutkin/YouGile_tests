from Page.auth_page import Auth
from Page.UI_page import MainPage
import allure

@allure.feature("YouGile UI")
def test_ui(driver):
    auth = Auth(driver)
    main = MainPage(driver)
    
    auth.send_login()
    main.creat_project()
    main.creat_colum()
    main.creat_vosk()
    main.delete_colum()
    main.creat_board()
    
    driver.implicitly_wait(2)
    driver.quit()
