import allure
import pytest

from tests import data


@allure.id("FC-FUN-01")
@allure.title("🚀 Расчет межзвездного полета на Parker Probe")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.functional
def test_parker_probe_interstellar_calculation(flight):
    """
    Сценарий:
    1. Выбрать систему и планету в секции отправления (Dep System / Dep Planet).
    2. Выбрать систему и планету в секции прибытия (Arr System / Arr Planet).
    3. Выбрать тип корабля "Parker Probe (197 km/s)".
    4. Нажать кнопку "Start".
    5. Проверить: в выдаче появляется корректное значение расчетов.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.ALPHA_CENTAURI_CALC_ID_SYSTEM,
        arr_planet=data.PROXIMA_B_CALC_SELECT,
    )
    flight.select_ship(parker=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_flight_time(years=7678, months=4, days=0)


@allure.id("FC-FUN-02")
@allure.title("🚀 Расчет межзвездного полета на Light Drive 0.1c")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_interstellar_flight_light_drive_calculation(flight):
    """
    Сценарий:
    1. Выбрать систему и планету в секции отправления (Dep System / Dep Planet).
    2. Выбрать систему и планету в секции прибытия (Arr System / Arr Planet).
    3. Выбрать тип корабля "Light Drive (0.1 c)".
    4. Нажать кнопку "Start".
    5. Проверить: в выдаче появляется корректное значение расчетов.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.TAU_CETI_CALC_ID_SYSTEM,
        arr_planet=data.TAU_CETI_F_CALC_SELECT,
    )
    flight.select_ship(light=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_flight_time(years=137, months=4, days=23)


@allure.id("FC-FUN-03")
@allure.title("🚀 Расчет межзвездного полета на Warp Drive 0.5c")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_interstellar_flight_warp_drive_calculation(flight):
    """
    Сценарий:
    1. Выбрать систему и планету в секции отправления (Dep System / Dep Planet).
    2. Выбрать систему и планету в секции прибытия (Arr System / Arr Planet).
    3. Выбрать тип корабля "Warp Drive (0.5 c)".
    4. Нажать кнопку "Start".
    5. Проверить: в выдаче появляется корректное значение расчетов.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.TRAPPIST_1_CALC_ID_SYSTEM,
        arr_planet=data.TRAPPIST_1H_CALC_SELECT,
    )
    flight.select_ship(warp=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_flight_time(years=91, months=9, days=27)


@allure.id("FC-FUN-04")
@allure.title("🔍 Фильтрация списка планет в селекторе отправления при выборе системы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_departure_planet_filtering_by_system_selection(flight):
    """
    Сценарий:
    1. Выбрать систему в поле "Dep System".
    2. Открыть выпадающий список "Dep Planet".
    3. Проверить: в списке видна планета выбранной системы.
    4. Проверить: по одной планете из других систем скрыты в списке.
    """

    # 🎬 ARRANGE
    flight.select_dep_system(data.SOL_CALC_ID_SYSTEM)

    # ⚡ ACT
    flight.dep_planet_select.click()

    # ✅ ASSERT
    flight.verify_dep_planets_populated(
        system_id=data.SOL_CALC_ID_SYSTEM,
        expected_planet_id=data.EARTH_CALC_SELECT,
        unexpected_planet_ids=[
            data.PROXIMA_B_CALC_SELECT,
            data.EPSILON_ERIDANI_C_CALC_SELECT,
            data.TAU_CETI_E_CALC_SELECT,
            data.TEEGARDEN_B_CALC_SELECT,
            data.TRAPPIST_1B_CALC_SELECT,
        ],
    )


@allure.id("FC-FUN-05")
@allure.title("🔍 Фильтрация списка планет в селекторе прибытия при выборе системы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_arrival_planet_filtering_by_system_selection(flight):
    """
    Сценарий:
    1. Выбрать систему в поле "Arr System".
    2. Открыть выпадающий список "Arr Planet".
    3. Проверить: в списке видна планета выбранной системы.
    4. Проверить: по одной планете из других систем скрыты в списке.
    """

    # 🎬 ARRANGE
    flight.select_arr_system(data.SOL_CALC_ID_SYSTEM)

    # ⚡ ACT
    flight.arr_planet_select.click()

    # ✅ ASSERT
    flight.verify_arr_planets_populated(
        system_id=data.SOL_CALC_ID_SYSTEM,
        expected_planet_id=data.EARTH_CALC_SELECT,
        unexpected_planet_ids=[
            data.PROXIMA_B_CALC_SELECT,
            data.EPSILON_ERIDANI_C_CALC_SELECT,
            data.TAU_CETI_E_CALC_SELECT,
            data.TEEGARDEN_B_CALC_SELECT,
            data.TRAPPIST_1B_CALC_SELECT,
        ],
    )


@allure.id("FC-FUN-06")
@allure.title("🧹 Успешный сброс формы (Clear)")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_verify_successful_form_clear(flight):
    """
    Сценарий:
    1. Выбрать систему и планету в секции отправления (Dep System / Dep Planet).
    2. Выбрать систему и планету в секции прибытия (Arr System / Arr Planet).
    3. Выбрать тип корабля "Warp Drive (0.5 c)".
    4. Нажать кнопку "Clear".
    5. Проверить: все селекты полей сброшены на "— Select —".
    6. Проверить: радио-кнопка корабля снята.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.MARS_CALC_SELECT,
        arr_system=data.TAU_CETI_CALC_ID_SYSTEM,
        arr_planet=data.TAU_CETI_F_CALC_SELECT,
    )
    flight.select_ship(warp=True)

    # ⚡ ACT
    flight.click_clear()

    # ✅ ASSERT
    flight.verify_form_cleared()
    flight.verify_ship_selection_cleared()


@allure.id("FC-FUN-07")
@allure.title("ℹ️ Открытие модального окна Info")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.functional
def test_opening_info_modal(flight):
    """
    Сценарий:
    1. Нажать на кнопку 'Info'.
    2. Проверить: открывается модальное окно информации. 
    """

    # ⚡ ACT
    flight.click_info()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.info_modal, 'visible')
