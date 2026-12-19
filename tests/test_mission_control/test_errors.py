import allure
import pytest

from pages.mission_control import MissionControlPage
from tests import data


@allure.id("CAS-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу 'Mission controlo page'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'login.html'.
    """

    # ⚡ ACT
    mission_control = MissionControlPage()
    mission_control.open_unauthenticated(data.MISSION_CONTROL_URL)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED
    )
    mission_control.verify_telemetry_color_with_cassandra(red=True)
    mission_control.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_redirect_corrupted_session_mission_control(login_page):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Mission Control Page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 2.0 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login_page.set_corrupted_user_data(check_session=True)

    mission_control = MissionControlPage()
    mission_control.open()

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED
    )
    mission_control.verify_telemetry_color_with_cassandra(red=True)
    mission_control.wait_for_url(data.LOGIN_URL)
    mission_control.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CAS-03")
@allure.title("⚠️ Попытка сохранить Карту 1 без выбора планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_1_no_planet(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Нажать на карточку 1.
    4. Нажать на кнопку "Accept".
    5. Проверить: открывается модалка ошибок с текстом "Mission parameters incomplete.
    Please select a destination planet.".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.error_message_modal,
        data.RED_ERROR_DESTINATION_PLANET,
    )


@allure.id("CAS-04")
@allure.title("⚠️ Попытка сохранить Карту 2 без выбора директивы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_2_no_directive(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Заполнить карту 1.
    3. Открыть карту 2.
    4. Нажать на кнопку "Accept".
    5. Проверить: открывается модалка ошибок с текстом "Please select
    a mission directive.".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )

    # ⚡ ACT
    mission_control.click_card(2)
    mission_control.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.error_message_modal,
        data.RED_ERROR_DIRECTIVE,
    )


@allure.id("CAS-05")
@allure.title("⚠️ Попытка сохранить Карту 3 без выбора двигателя")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_3_no_drive_type(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Заполнить карты 1-2.
    3. Открыть карту 3.
    4. Нажать на кнопку "Accept".
    5. Проверить: открывается модалка ошибок с текстом "Please select a Drive Type.".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.error_message_modal,
        data.RED_ERROR_DRIVE_TYPE,
    )


@allure.id("CAS-06")
@allure.title("⚠️ Попытка сохранить карту 4 без выбора модификаторов")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_4_no_configuration(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission Control'.
    2. Заполнить карты 1-3.
    3. Открыть Карту 4, нажать "Start Configuration".
    4. На шаге 1 кликнуть "Next" без выбора → проверить Error Modal.
    5. Выбрать значение, перейти к шагу 2.
    6. На шаге 2 кликнуть "Next" без выбора → проверить Error Modal.
    7. Выбрать значение, перейти к шагу 3.
    8. На шаге 3 кликнуть "Accept" без выбора → проверить Error Modal.

    Ожидаемые тексты ошибок:
    - Шаг 1: "Please select a Sensor Array configuration."
    - Шаг 2: "Please select a Shield System configuration."
    - Шаг 3: "Please select a Flight Control System configuration."
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)

    # ⚡ ACT 1: Кликаем по кнопке "Next" на 1 шаге
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_next_btn()

    # ✅ ASSERT 1: Проверяем текст ошибки на 1 шаге
    mission_control.verify_text(
        mission_control.error_message_modal, data.RED_ERROR_SENSOR
    )
    mission_control.close_error_modal()

    # ⚡ ACT 2: Выбираем значение на 1 шаге и переходим на 2 шаг
    mission_control.select_config_orb(orb_name="sensors_basic")
    mission_control.click_next_btn()
    mission_control.click_next_btn()

    # ✅ ASSERT 2: Проверяем текст ошибки на 2 шаге
    mission_control.verify_text(
        mission_control.error_message_modal, data.RED_ERROR_SHIELD
    )
    mission_control.close_error_modal()

    # ⚡ ACT 3: Выбираем значение на 2 шаге и переходим на 3 шаг
    mission_control.select_config_orb(orb_name="shields_minimal")
    mission_control.click_next_btn()
    mission_control.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT 3: Проверяем текст ошибки на 3 шаге
    mission_control.verify_text(
        mission_control.error_message_modal, data.RED_ERROR_SYSTEM
    )


@allure.id("CAS-07")
@allure.title("⚠️ Попытка сохранить Карту 5 без расчёта траектории")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_5_no_trajectory(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Заполнить карты 1-4.
    3. Открыть карту 5.
    4. Нажать на кнопку "Accept".
    5. Проверить: открывается модалка ошибок с текстом "Trajectory calculation required.
    Click on the route to begin.".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission_control.fill_card_4(
        sensors="sensors_deep",
        shields="shields_full",
        control="control_ai",
    )

    # ⚡ ACT
    mission_control.click_card(5)
    mission_control.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.error_message_modal,
        data.RED_ERROR_TRAJECTORY,
    )


@allure.id("CAS-08")
@allure.title("🔒 Попытка кликнуть по заблокированной карточке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_click_on_locked_card(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Попытаться кликнуть по Карточке 2.
    4. Проверить: клик не обрабатывается, модалка не открывается.
    5. Проверить: карточка остаётся в состоянии lock с заголовком "CLASSIFIED"..
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.card_2.click()

    # ✅ ASSERT
    mission_control.verify_text(mission_control.card_2_title, data.CLASSIFIED)
    mission_control.verify_element_visibility(
        {
            mission_control.modal_card_2_type_orbital: "hidden",
            mission_control.card_2_lock: "visible",
        }
    )


@allure.id("CAS-09")
@allure.title("🔒 Попытка кликнуть по CASSANDRA до заполнения всех карточек")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_click_cassandra_before_all_cards_filled(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Проверить: кнопка "CASSANDRA" имеет атрибут disabled.
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, 'disabled'
    )
