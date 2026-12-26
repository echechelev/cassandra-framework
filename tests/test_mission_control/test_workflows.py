from datetime import datetime

import allure
import pytest
from dateutil.relativedelta import relativedelta

from tests import data


@allure.id("CAS-01")
@allure.title("🗺️ Полный цикл планирования миссии")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_complete_mission_planning_workflow(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Нажать на кнопку "Cassandra".
    5. Дождаться появления Post Launch Screen.
    6. Проверить: текст заголовка Post Launch Screen - "Mission Launched"
    7. Проверить: destination - "TAU CETI F".
    8. Проверить: speed - "0.42c".
    9. Проверить: flight Time - "32y 8m 18d".
    10. Проверить: launch Time - "Dec 24, 2026".
    11. Проверить: est. Arrival - "Sep 11, 2059".
    12. Проверить: success Probability - "70%".
    13. Проверить: кнопка "NEW MISSION" - активна.
    """

    # 📅 Рассчитываем ожидаемые даты динамически
    launch_date = datetime.now()
    expected_arrival = launch_date + relativedelta(years=32, months=8, days=18)

    expected_launch_str = launch_date.strftime("%b %d, %Y")
    expected_arrival_str = expected_arrival.strftime("%b %d, %Y")

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_cassandra_btn()
    mission_control.skip_animation_and_video()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.launch_screen_new_mission_btn, "enabled"
    )
    mission_control.verify_text(
        {
            mission_control.launch_screen_title: data.LAUNCHED_SCREEN_TITLE,
            mission_control.launch_screen_destination: data.TAU_CETI_F_NAME,
            mission_control.launch_screen_speed: "0.42c",
            mission_control.launch_screen_flight_time: "32y 8m 18d",
            mission_control.launch_screen_launch_time: expected_launch_str,
            mission_control.launch_screen_eta: expected_arrival_str,
            mission_control.launch_screen_success: "70%",
        }
    )


@allure.id("CAS-02")
@allure.title("👁️ Повторное открытие Карты 5 в режиме просмотра")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_card_5_reopens_in_view_mode(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть снова Карту 5 для просмотра.
    5. Проверить: заголовок модалки "Mission Trajectory".
    6. Проверить: значение "Total Speed" - "0.42c".
    7. Проверить: значение "Total Time" - "32y 8m 18d".
    8. Проверить: значение "Total Success" - "70%".
    9. Проверить: кнопка "Accept" не видна.
    10. Проверить: кнопка "Save" видна.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_card(5)

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )
    mission_control.verify_text(
        {
            mission_control.modal_card_5_title: data.CARD_5_TITLE,
            mission_control.modal_card_5_speed_value: "0.42c",
            mission_control.modal_card_5_time_value: "32y 8m 18d",
            mission_control.modal_card_5_success_value: "70%",
        }
    )


@allure.id("CAS-03")
@allure.title("🔄 Каскадный сброс при изменении Карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_cascade_reset_on_card_1_change(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть карту 1 и изменить планету - Tau Ceti H.
    5. Нажать на кнопку "Save"
    6. Проверить: открывается модальное окно, со списком сбрасываемых ключей.
    7. В модальном окне подтверждения нажать на кнопку "Confirm reset".
    8. Проверить: карточка 2 имеет заголовок "Mission Directive", разблокирована.
    9. Проверить: карточки 3-5 имеют заголовок "CLASSIFIED", заблокированы.
    10. Проверить: DirectiveCard2/VesselCard3/ConfigurationCard4/TrajectoryCard5 удалены из sessionStorage.
    11. Проверить: кнопка CASSANDRA заблокирована
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    mission_control.fill_card_5()

    # ⚡ ACT 1: Открываем карту 1, меняем планету и жмем сохранить
    mission_control.click_card(1)
    mission_control.select_arrival_planet(data.TAU_CETI_H_NAME_MC)
    mission_control.click_save_btn(check_disappeared=False)

    # ✅ ASSERT 1: Проверяем список ключей для сброса в модалке
    mission_control.verify_text_list(
        mission_control.reset_modal_container,
        [
            data.MODULE_2,
            data.MODULE_3,
            data.MODULE_4,
            data.MODULE_5,
        ],
    )

    # ⚡ ACT 2: Закрываем модалку сброса
    mission_control.click_confirm_btn()

    # ✅ ASSERT 2: Проверяем все остальное
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )

    mission_control.verify_text(
        {
            mission_control.card_2_title: data.CARD_2_TITLE,
            mission_control.card_3_title: data.CLASSIFIED,
            mission_control.card_4_title: data.CLASSIFIED,
            mission_control.card_5_title: data.CLASSIFIED,
        }
    )
    mission_control.verify_session_storage_key(
        [
            data.DIRECTIVE_CARD_KEY,
            data.VESSEL_CARD_KEY,
            data.CONFIGURATION_CARD_KEY,
            data.TRAJECTORY_CARD_KEY,
        ],
        expected_present=False,
    )


@allure.id("CAS-04")
@allure.title("🔄 Каскадный сброс при изменении Карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_cascade_reset_on_card_2_change(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть карту 2 и изменить директиву - EXPEDITION.
    5. Нажать на кнопку "Save"
    6. Проверить: открывается модальное окно, со списком сбрасываемых ключей.
    7. В модальном окне подтверждения нажать на кнопку "Confirm reset".
    8. Проверить: карточка 3 имеет заголовок "Mission Vessel", разблокирована.
    9. Проверить: карточки 4-5 имеют заголовок "CLASSIFIED", заблокированы.
    10. Проверить: VesselCard3/ConfigurationCard4/TrajectoryCard5 удалены из sessionStorage.
    11. Проверить: кнопка CASSANDRA заблокирована.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    mission_control.fill_card_5()

    # ⚡ ACT 1: Открываем карту 2, меняем директиву и жмем сохранить
    mission_control.click_card(2)
    mission_control.click_directive(expedition=True)
    mission_control.click_save_btn(check_disappeared=False)

    # ✅ ASSERT 1: Проверяем список ключей для сброса в модалке
    mission_control.verify_text_list(
        mission_control.reset_modal_container,
        [
            data.MODULE_3,
            data.MODULE_4,
            data.MODULE_5,
        ],
    )

    # ⚡ ACT 2: Закрываем модалку сброса
    mission_control.click_confirm_btn()

    # ✅ ASSERT 2: Проверяем все остальное
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )
    mission_control.verify_text(
        {
            mission_control.card_3_title: data.CARD_3_TITLE,
            mission_control.card_4_title: data.CLASSIFIED,
            mission_control.card_5_title: data.CLASSIFIED,
        }
    )
    mission_control.verify_session_storage_key(
        [
            data.VESSEL_CARD_KEY,
            data.CONFIGURATION_CARD_KEY,
            data.TRAJECTORY_CARD_KEY,
        ],
        expected_present=False,
    )


@allure.id("CAS-05")
@allure.title("🔄 Каскадный сброс при изменении Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_cascade_reset_on_card_3_change(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть карту 3 и изменить двигатель - Plasma Drive.
    5. Нажать на кнопку "Save"
    6. Проверить: открывается модальное окно, со списком сбрасываемых ключей.
    7. В модальном окне подтверждения нажать на кнопку "Confirm reset".
    8. Проверить: карточка 4 имеет заголовок "Mission Configuration", разблокирована.
    9. Проверить: карточка 5 имеет заголовок "CLASSIFIED", заблокирована.
    10. Проверить: ConfigurationCard4/TrajectoryCard5 удалены из sessionStorage.
    11. Проверить: кнопка CASSANDRA заблокирована.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    mission_control.fill_card_5()

    # ⚡ ACT 1: Открываем карту 3, меняем двигатель и жмем сохранить
    mission_control.click_card(3)
    mission_control.select_drive_type(data.DRIVE_PLASMA)
    mission_control.click_save_btn(check_disappeared=False)

    # ✅ ASSERT 1: Проверяем список ключей для сброса в модалке
    mission_control.verify_text_list(
        mission_control.reset_modal_container,
        [
            data.MODULE_4,
            data.MODULE_5,
        ],
    )

    # ⚡ ACT 2: Закрываем модалку сброса
    mission_control.click_confirm_btn()

    # ✅ ASSERT 2: Проверяем все остальное
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )
    mission_control.verify_text(
        {
            mission_control.card_4_title: data.CARD_4_TITLE,
            mission_control.card_5_title: data.CLASSIFIED,
        }
    )
    mission_control.verify_session_storage_key(
        [
            data.CONFIGURATION_CARD_KEY,
            data.TRAJECTORY_CARD_KEY,
        ],
        expected_present=False,
    )


@allure.id("CAS-06")
@allure.title("🔄 Каскадный сброс при изменении Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_cascade_reset_on_card_4_change(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть карту 4 и изменить конфигурацию - Standard Array/Medium Shields/Control ADAPTIVE AI.
    5. Нажать на кнопку "Save"
    6. Проверить: открывается модальное окно со списком сбрасываемых ключей.
    7. В модальном окне подтверждения нажать на кнопку "Confirm reset".
    8. Проверить: карточка 5 имеет заголовок "Mission Trajectory", разблокирована.
    9. Проверить: TrajectoryCard5 удален из sessionStorage.
    10. Проверить: кнопка CASSANDRA заблокирована.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT 1: Открываем карту 4, меняем конфигурацию и жмем сохранить
    mission_control.click_card(4, skip_button_check=True)
    mission_control.click_config_orb(data.ORB_SENSORS_BASIC)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_MINIMAL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_PROGRAMMED)
    mission_control.click_save_btn(check_disappeared=False)

    # ✅ ASSERT 1: Проверяем список ключей для сброса в модалке
    mission_control.verify_text(mission_control.reset_modal_container, data.MODULE_5)

    # ⚡ ACT 2: Закрываем модалку сброса
    mission_control.click_confirm_btn()

    # ✅ ASSERT 2: Проверяем все остальное
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )
    mission_control.verify_text(
        mission_control.card_5_title,
        data.CARD_5_TITLE,
    )
    mission_control.verify_session_storage_key(
        data.TRAJECTORY_CARD_KEY, expected_present=False
    )


@allure.id("CAS-07")
@allure.title("🔄 Повторное открытие карты 4 после каскадного сброса")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_reopen_card_4_after_cascade_reset(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-4.
    4. Открыть карту 3 изменить двигатель.
    5. Нажать кнопку "Save"
    6. На форме модалки сброса нажать кнопку "Confirm reset".
    7. Снова открыть карту 4.
    8. Проверить: открывается модалка карты 4 с заголовком "Mission Configuration".
    9. Проверить: кнопка "Start Configuration" видна.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.select_drive_type(data.DRIVE_PLASMA)
    mission_control.click_save_btn(check_disappeared=False)
    mission_control.click_reset_confirm_btn()
    mission_control.click_card(4)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_title, data.CARD_4_TITLE)
    mission_control.verify_element_visibility(
        mission_control.modal_card_4_start_config_btn, "visible"
    )


@allure.id("CAS-08")
@allure.title("🔄 Изменение Карты 2 без заполненной Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_card_2_update_without_card_3_no_reset_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Снова открыть карту 2 и изменить ее.
    5. Проверить: reset Confirm Modal не показывается.
    6. Проверить: карта 2 сохраняет новые данные.
    7. Проверить: карта 3 остаётся разблокированной.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.click_card(2)
    mission_control.click_directive(expedition=True)
    mission_control.click_save_btn()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.reset_modal_container, "hidden"
    )
    mission_control.verify_text(
        {
            mission_control.card_2_directive_name: data.DIRECTIVE_EXPEDITION,
            mission_control.card_3_title: data.CARD_3_TITLE,
        }
    )


@allure.id("CAS-09")
@allure.title("🚫 Отмена каскадного сброса карточек")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_cancel_cascade_reset(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть Карту 1, изменить планету.
    5. В модальном окне подтверждения нажать на кнопку "Cancel".
    6. Нажать на кнопку "Cancel" на форме заполнения Карты 1.
    7. Проверить: модальное окно подтверждения закрывается.
    8. Проверить: форма карты 1 закрывается.
    9. Проверить: имя планеты на карте 1 не изменяется.
    10. Проверить: карточки 2-5 сохраняют имена заголовков.
    11. Проверить: кнопка CASSANDRA остаётся активной.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_card(1)
    mission_control.select_arrival_planet(data.TAU_CETI_H_NAME_MC)
    mission_control.click_save_btn(check_disappeared=False)
    mission_control.click_reset_cancel_btn()
    mission_control.click_cancel_btn()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "enabled"
    )
    mission_control.verify_element_visibility(
        {
            mission_control.reset_modal_container: "hidden",
            mission_control.card_modal_container: "hidden",
        }
    )
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TAU_CETI_F_NAME,
            mission_control.card_2_title: data.CARD_2_TITLE,
            mission_control.card_3_title: data.CARD_3_TITLE,
            mission_control.card_4_title: data.CARD_4_TITLE,
            mission_control.card_5_title: data.CARD_5_TITLE,
        }
    )


@allure.id("CAS-10")
@allure.title("🚀 Навигация на Dashboard")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_dashboard_navigation(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Нажать на кнопку "DASHBOARD".
    4.  Проверить: происходит переход на "dashboard.html".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_dashboard()

    # ✅ ASSERT
    mission_control.wait_for_url(data.DASHBOARD_URL)


@allure.id("CAS-11")
@allure.title("🔙 Возврат на логин через New Mission")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_return_to_login_via_new_mission(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-5.
    4. Нажать на кнопку "CASSANDRA" и дождаться появления "Post Launch Screen".
    5. Нажать "New Mission".
    6. Проверить: sessionStorage очищается.
    7.  Проверить: происходит переход на "login.html".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_cassandra_btn()
    mission_control.skip_animation_and_video()
    mission_control.launch_screen_new_mission_btn.click()

    # ✅ ASSERT
    mission_control.wait_for_url(data.LOGIN_URL)
    mission_control.verify_session_storage_key(
        [
            "currentUser",
            "uplinkCompleted",
            "DestinationCard1",
            "DirectiveCard2",
            "VesselCard3",
            "ConfigurationCard4",
            "TrajectoryCard5",
            "missionLaunched",
        ],
        expected_present=False,
    )


@allure.id("CAS-12")
@allure.title("💾 Восстановление после навигации Dashboard → Mission Control")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.workflows
def test_state_restoration_after_dashboard_navigation(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-3.
    4. Нажать на кнопку "Dashboard".
    5. Нажать на кнопку "Mission Control".
    6. Проверить: url соответствует "mission-control.html".
    7. Проверить: карты 1-3 сохранили данные.
    8. Проверить: текст телеметрии "AURORA, CHOOSE YOUR MISSION CONFIGURATION.".
    9. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(data.DRIVE_ION)

    # ⚡ ACT
    mission_control.click_dashboard()
    mission_control.click_mission_control()

    # ✅ ASSERT
    mission_control.wait_for_url(data.MISSION_CONTROL_URL)
    mission_control.verify_telemetry_color_with_cassandra(green=True)
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TRAPPIST_1H_NAME,
            mission_control.card_2_directive_name: data.DIRECTIVE_ORBITAL,
            mission_control.card_3_engine_name: data.DRIVE_ION,
            mission_control.system_telemetry: data.GREEN_TELEMETRY_MISSION_CONFIGURATION,
        }
    )
