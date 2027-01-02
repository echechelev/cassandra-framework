import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🚫  Валидация контента страницы при загрузке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.regress
@pytest.mark.flight_calc
@pytest.mark.smoke
def test_access_denied_redirect_on_empty_storage_1():
    """
    Сценарий:
    1. Перейти на страницу 'Flight calc page'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Провер
    """


@allure.id("CAS-01")
@allure.title("🔄  Валидация сброса формы после навигации")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.regress
@pytest.mark.flight_calc
@pytest.mark.smoke
def test_voyager_flight_earth_to_mars(flight):
    """
    Сценарий:
    1. Перейти на страницу 'Flight calc page'.
    2. Выбрать систему "Sol" в поле Dep System.
    3. Выбрать планету 'Earth' в поле Dep Planet.
    4. Выбрать систему "Sol" в поле Arr System.
    5. Выбрать планету 'Mars' в поле Arr Planet.
    6. Выбрать тип корабля 'Voyager (16 km/s)'.
    7. Нажать кнопку 'Start'.
    8. Проверить: в выдаче появляется значение '0 years 6 months and 26 days'.
    9. Нажать на кнопку 'Dashboard'.
    10. Проверить: URL меняется на 'dashboard.html'.
    11. Нажать на кнопку 'Flight Calc'.
    12. Проверить: URL меняется на 'flight-calc.html'.
    13. Проверить: все поля пустые.
    14. Проверить: кнопки кораблей не нажаты.
    """

    # ⚡ ACT
    flight.select_dep_system(data.SOL_CALC_ID_SYSTEM)
    flight.select_dep_planet(data.EARTH_CALC_SELECT)
    flight.select_arr_system(data.SOL_CALC_ID_SYSTEM)
    flight.select_arr_planet(data.MARS_CALC_SELECT)
    flight.select_ship(voyager=True)
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_flight_time(years=0, months=6, days=26)

    # ⚡ ACT
    flight.click_dashboard()

    # ✅ ASSERT
    flight.wait_for_url(data.DASHBOARD_URL)

    # ⚡ ACT
    flight.click_browser_back()

    # ✅ ASSERT
    flight.wait_for_url(data.FLIGHT_CALC_URL)
    flight.verify_form_cleared()


@allure.id("CAS-01")
@allure.title("🚫  Валидация контента модального окна Info")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.regress
@pytest.mark.flight_calc
@pytest.mark.smoke
def test_access_denied_redirect_on_empty_storage():
    pass


"""
    Сценарий:
    1. Перейти на страницу 'Flight calc page'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Провер
    """
