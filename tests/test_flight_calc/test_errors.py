import allure
import pytest

from pages.flight_calc import FlightCalcPage
from tests import data


@allure.id("FC-ERR-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Очистить sessionStorage (удалить currentUser).
    3. Перейти на страницу "Flight-calc.html" и перезагрузить её.
    4. Проверить: текст и цвет телеметрии (ошибка доступа).
    5. Проверить: происходит автоматический редирект на "login.html".
    """

    # ⚡ ACT
    flight = FlightCalcPage()
    flight.open_unauthenticated(data.FLIGHT_CALC_URL)

    # ✅ ASSERT
    flight.verify_telemetry_message_color(red=True)
    flight.verify_text(flight.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    flight.wait_for_url(data.LOGIN_URL)


@allure.id("FC-ERR-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_redirect_corrupted_session_mission_control(login):
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу "Flight-calc.html".
    4. Проверить: текст и цвет телеметрии.
    5. Проверить: происходит редирект на "login.html".
    6. Проверить: ключ 'currentUser' удалён из sessionStorage после редиректа.
    """

    # ⚡ ACT
    login.set_corrupted_user_data(check_session=True)

    flight = FlightCalcPage()
    flight.open()

    # ✅ ASSERT
    flight.verify_telemetry_message_color(red=True)
    flight.verify_text(flight.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    flight.wait_for_url(data.LOGIN_URL)
    flight.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("FC-ERR-03")
@allure.title("🚫 Нельзя произвести расчет без выбора системы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_cannot_calculate_without_system(flight):
    """
    Сценарий:
    1. Нажать на кнопку "Start".
    2. Проверить: открывается модальное окно с предупреждением.
    3. Проверить: текст предупреждения соответствует ожидаемому.
    """

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.alert_modal, "visible")
    flight.verify_text(flight.alert_modal, data.CALC_MODAL_SELECT_SYSTEMS)


@allure.id("FC-ERR-04")
@allure.title("🚫 Нельзя произвести расчет без выбора планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_cannot_calculate_without_planet(flight):
    """
    Сценарий:
    1. Выбрать системы в секциях отправления и прибытия (Dep System / Arr System).
    2. Нажать на кнопку "Start".
    3. Проверить: открывается модальное окно с предупреждением.
    4. Проверить: текст предупреждения соответствует ожидаемому.
    """

    # ⚡ ACT
    flight.select_dep_system(data.SOL_CALC_ID_SYSTEM)
    flight.select_arr_system(data.SOL_CALC_ID_SYSTEM)
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.alert_modal, "visible")
    flight.verify_text(flight.alert_modal, data.CALC_MODAL_SELECT_PLANETS)


@allure.id("FC-ERR-05")
@allure.title("🚫 Нельзя произвести расчет без выбора корабля")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_cannot_calculate_without_vessel(flight):
    """
    Сценарий:
    1. Выбрать системы в секциях отправления и прибытия (Dep System / Arr System).
    2. Выбрать планеты в секциях отправления и прибытия (Dep Planet / Arr Planet).
    3. Нажать на кнопку "Start".
    4. Проверить: открывается модальное окно с предупреждением.
    5. Проверить: текст предупреждения соответствует ожидаемому.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.SOL_CALC_ID_SYSTEM,
        arr_planet=data.MARS_CALC_SELECT,
    )

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.alert_modal, "visible")
    flight.verify_text(flight.alert_modal, data.CALC_MODAL_SELECT_VESSEL)


@allure.id("FC-ERR-06")
@allure.title("⚠️ Попытка полета внутри системы Light Drive")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_intra_system_light_drive_warning(flight):
    """
    Сценарий:
    1. Выбрать системы в секциях отправления и прибытия (Dep System / Arr System).
    2. Выбрать планеты в секциях отправления и прибытия (Dep Planet / Arr Planet).
    3. Выбрать тип корабля 'Light Drive (0.1 c)'.
    4. Нажать кнопку 'Start'.
    5. Проверить: открывается модальное окно с ошибкой.
    6. Проверить: текст предупреждения соответствует ожидаемому.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.SOL_CALC_ID_SYSTEM,
        arr_planet=data.MARS_CALC_SELECT,
    )
    flight.select_ship(light=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.warning_modal, "visible")
    flight.verify_text(flight.warning_modal, data.CALC_MODAL_WARNING_MIN_DISTANCE)


@allure.id("FC-ERR-07")
@allure.title("⚠️ Попытка полета внутри системы на Warp Drive")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.errors
def test_intra_system_warp_drive_warning(flight):
    """
    Сценарий:
    1. Выбрать системы в секциях отправления и прибытия (Dep System / Arr System).
    2. Выбрать планеты в секциях отправления и прибытия (Dep Planet / Arr Planet).
    3. Выбрать тип корабля 'Warp Drive (0.5 c)'.
    4. Нажать кнопку 'Start'.
    5. Проверить: открывается модальное окно с ошибкой.
    6. Проверить: текст предупреждения соответствует ожидаемому.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.SOL_CALC_ID_SYSTEM,
        arr_planet=data.MARS_CALC_SELECT,
    )
    flight.select_ship(warp=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_element_visibility(flight.warning_modal, "visible")
    flight.verify_text(flight.warning_modal, data.CALC_MODAL_WARNING_MIN_DISTANCE)
