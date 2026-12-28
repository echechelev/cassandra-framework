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
    1. Перейти на страницу 'Mission control page'.
    2. Проверить: текст телеметрии становится красным и содержит 'ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 2 сек происходит автоматический редирект на 'login.html'.
    """

    # ⚡ ACT
    mission = MissionControlPage()
    mission.open_unauthenticated(data.MISSION_CONTROL_URL)

    # ✅ ASSERT
    mission.verify_text(mission.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    mission.verify_telemetry_color_with_cassandra(red=True)
    mission.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_redirect_corrupted_session_mission(login):
    """
    Сценарий:
    1. Открыть страницу 'Login Page'".
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Mission Control Page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 2.0 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login.set_corrupted_user_data(check_session=True)

    mission = MissionControlPage()
    mission.open()

    # ✅ ASSERT
    mission.verify_text(mission.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    mission.verify_telemetry_color_with_cassandra(red=True)
    mission.wait_for_url(data.LOGIN_URL)
    mission.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CAS-03")
@allure.title("⚠️ Попытка сохранить Карту 1 без выбора планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_1_no_planet(mission):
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
    mission.click_plan_mission_btn()
    mission.click_card(1)
    mission.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission.verify_text(
        mission.error_message_modal,
        data.RED_ERROR_DESTINATION_PLANET,
    )


@allure.id("CAS-04")
@allure.title("⚠️ Попытка сохранить Карту 2 без выбора директивы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_2_no_directive(mission):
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
    mission.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )

    # ⚡ ACT
    mission.click_card(2)
    mission.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission.verify_text(
        mission.error_message_modal,
        data.RED_ERROR_DIRECTIVE,
    )


@allure.id("CAS-05")
@allure.title("⚠️ Попытка сохранить Карту 3 без выбора двигателя")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_3_no_drive_type(mission):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Заполнить карты 1-2.
    3. Открыть карту 3.
    4. Нажать на кнопку "Accept".
    5. Проверить: открывается модалка ошибок с текстом "Please select a Drive Type.".
    """

    # 🎬 ARRANGE
    mission.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission.click_card(3)
    mission.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission.verify_text(
        mission.error_message_modal,
        data.RED_ERROR_DRIVE_TYPE,
    )


@allure.id("CAS-06")
@allure.title("⚠️ Попытка сохранить карту 4 без выбора модификаторов")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_4_no_configuration(mission):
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
    mission.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)

    # ⚡ ACT 1: Кликаем по кнопке "Next" на 1 шаге
    mission.click_card(4)
    mission.click_start_config_btn()
    mission.click_next_btn()

    # ✅ ASSERT 1: Проверяем текст ошибки на 1 шаге
    mission.verify_text(mission.error_message_modal, data.RED_ERROR_SENSOR)
    mission.close_error_modal()

    # ⚡ ACT 2: Выбираем значение на 1 шаге и переходим на 2 шаг
    mission.click_config_orb(data.ORB_SENSORS_BASIC)
    mission.click_next_btn()
    mission.click_next_btn()

    # ✅ ASSERT 2: Проверяем текст ошибки на 2 шаге
    mission.verify_text(mission.error_message_modal, data.RED_ERROR_SHIELD)
    mission.close_error_modal()

    # ⚡ ACT 3: Выбираем значение на 2 шаге и переходим на 3 шаг
    mission.click_config_orb(data.ORB_SHIELDS_MINIMAL)
    mission.click_next_btn()
    mission.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT 3: Проверяем текст ошибки на 3 шаге
    mission.verify_text(mission.error_message_modal, data.RED_ERROR_SYSTEM)


@allure.id("CAS-07")
@allure.title("⚠️ Попытка сохранить Карту 5 без расчёта траектории")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_save_card_5_no_trajectory(mission):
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
    mission.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission.fill_card_4(
        sensors="sensors_deep",
        shields="shields_full",
        control="control_ai",
    )

    # ⚡ ACT
    mission.click_card(5)
    mission.click_accept_btn(check_disappeared=False)

    # ✅ ASSERT
    mission.verify_text(
        mission.error_message_modal,
        data.RED_ERROR_TRAJECTORY,
    )


@allure.id("CAS-08")
@allure.title("🔒 Попытка кликнуть по заблокированной карточке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_click_on_locked_card(mission):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Попытаться кликнуть по Карточке 2.
    4. Проверить: клик не обрабатывается, модалка не открывается.
    5. Проверить: карточка остаётся в состоянии lock с заголовком "CLASSIFIED"..
    """

    # ⚡ ACT
    mission.click_plan_mission_btn()
    mission.card_2.click()

    # ✅ ASSERT
    mission.verify_text(mission.card_2_title, data.CLASSIFIED)
    mission.verify_element_visibility(
        {
            mission.modal_card_2_type_orbital: "hidden",
            mission.card_2_lock: "visible",
        }
    )


@allure.id("CAS-09")
@allure.title("🔒 Попытка кликнуть по CASSANDRA до заполнения всех карточек")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_click_cassandra_before_all_cards_filled(mission):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Проверить: кнопка "CASSANDRA" имеет атрибут disabled.
    """

    # ⚡ ACT
    mission.click_plan_mission_btn()

    # ✅ ASSERT
    mission.verify_element_state(mission.cassandra_launch_btn, "disabled")
