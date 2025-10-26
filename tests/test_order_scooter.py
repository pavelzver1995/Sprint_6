import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from data import TestData


@allure.feature("Заказ самоката")
@allure.story("Позитивный сценарий: заполнение формы и подтверждение")
class TestOrderScooter:
    @allure.title("Позитивный сценарий заказа самоката")
    @pytest.mark.parametrize(
        "user, order_button_location",
        [
            (TestData.USER_1, "up"),
            (TestData.USER_2, "down")
        ]
    )
    def test_order_scooter_with_order_buttons_positive_flow(self, driver, user, order_button_location):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.close_cookie_banner()

        # Добавляем ожидание перед кликом на кнопку заказа
        if order_button_location == "up":
            main_page.wait_for_element_clickable(MainPageLocators.ORDER_BUTTON_UP)
            main_page.click_on_order_button_up()
        else:
            main_page.scroll_to_element(MainPageLocators.ORDER_BUTTON_DOWN)
            main_page.wait_for_element_clickable(MainPageLocators.ORDER_BUTTON_DOWN)
            main_page.click_on_order_button_down()

        order_page.fill_first_form(user)
        order_page.fill_second_form(user)

        order_page.confirm_order()
        assert order_page.is_order_placed()
        assert TestData.SUCCESS_MESSAGE in order_page.get_success_message()