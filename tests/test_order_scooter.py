import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import TestData


@allure.feature("Заказ самоката")
@allure.story("Позитивный сценарий: заполнение формы и подтверждение")
class TestOrderScooter:
    @allure.title("Заказ самоката через верхнюю кнопку 'Заказать'")
    def test_order_scooter_through_upper_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.close_cookie_banner()

        main_page.click_on_order_button_up()

        order_page.fill_first_form(TestData.USER_1)
        order_page.fill_second_form(TestData.USER_1)

        order_page.confirm_order()
        assert order_page.is_order_placed()
        assert TestData.SUCCESS_MESSAGE in order_page.get_success_message()

    @allure.title("Заказ самоката через нижнюю кнопку 'Заказать'")
    def test_order_scooter_through_lower_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.close_cookie_banner()

        main_page.click_on_order_button_down()

        order_page.fill_first_form(TestData.USER_2)
        order_page.fill_second_form(TestData.USER_2)

        order_page.confirm_order()
        assert order_page.is_order_placed()
        assert TestData.SUCCESS_MESSAGE in order_page.get_success_message()