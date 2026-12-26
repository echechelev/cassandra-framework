import allure
import pytest

from pages.mission_control import MissionControlPage
from tests import data


@allure.id("CAS-01")
@allure.title("🔒 Блокировка кнопки CASSANDRA в состоянии default")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_cassandra_button_is_disabled_by_default(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Проверить: кнопка "Cassandra" заблокирована.
    """

    # ✅ ASSERT:
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )


@allure.id("CAS-02")
@allure.title("🔓 Разблокировка Карты 2 после заполнения карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_card_2_enabled_after_fill_card_1(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карту 1.
    4. Проверить: карточка 2 имеет класс card-2-unlocked.
    5. Проверить: заголовок "Mission Directive".
    6. Проверить: подсказка "👆 Tap to begin" видима.
    """

    # ⚡ ACT
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.card_2_lock,
        "hidden",
    )
    mission_control.verify_text(
        {
            mission_control.card_2_title: data.CARD_2_TITLE,
            mission_control.card_2_tap_hint: data.TAP_HINT,
        }
    )


@allure.id("CAS-03")
@allure.title("🔓 Разблокировка Карты 3 после заполнения карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_card_3_enabled_after_fill_card_2(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Проверить: карточка 3 имеет класс card-3-unlocked.
    5. Проверить: заголовок "Mission Vessel".
    6. Проверить: подсказка "👆 Tap to begin" видима.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )

    # ⚡ ACT
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.card_3_lock,
        "hidden",
    )
    mission_control.verify_text(
        {
            mission_control.card_3_title: data.CARD_3_TITLE,
            mission_control.card_3_tap_hint: data.TAP_HINT,
        }
    )


@allure.id("CAS-04")
@allure.title("🔓 Разблокировка Карты 4 после заполнения карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_card_4_enabled_after_fill_card_3(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Проверить: карточка 4 имеет класс card-4-unlocked.
    5. Проверить: заголовок "Mission Configuration".
    6. Проверить: подсказка "👆 Tap to begin" видима.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.card_4_lock,
        "hidden",
    )
    mission_control.verify_text(
        {
            mission_control.card_4_title: data.CARD_4_TITLE,
            mission_control.card_4_tap_hint: data.TAP_HINT,
        }
    )


@allure.id("CAS-05")
@allure.title("🔓 Разблокировка Карты 5 после заполнения карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_card_5_enabled_after_fill_card_4(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-4.
    4. Проверить: карточка 5 имеет класс card-5-unlocked.
    5. Проверить: заголовок "Mission Trajectory".
    6. Проверить: подсказка "👆 Tap to begin" видима.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.card_5_lock,
        "hidden",
    )
    mission_control.verify_text(
        {
            mission_control.card_5_title: data.CARD_5_TITLE,
            mission_control.card_5_tap_hint: data.TAP_HINT,
        }
    )


@allure.id("CAS-06")
@allure.title("🔓 Активация кнопки CASSANDRA после заполнения всех карточек")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_cassandra_btn_enabled_after_all_cards(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-5.
    4. Проверить: кнопка "Cassandra" становится активной.
    5. Проверить: по кнопке можно кликнуть.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn,
        "enabled",
    )
    mission_control.verify_element_clickable(
        mission_control.cassandra_launch_btn,
    )


@allure.id("CAS-07")
@allure.title("🔒 Блокировка кнопки CASSANDRA сразу при клике")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_cassandra_button_locks_on_first_click(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-5.
    4. Нажать кнопку "CASSANDRA".
    5. Проверить: после первого клика: кнопка CASSANDRA блокируется.
    6. Попытаться нажать кнопку "CASSANDRA" повторно (второй клик).
    7. Проверить: после второго клика: состояние кнопки не изменилось.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT 1
    mission_control.click_cassandra_btn()

    # ✅ ASSERT 1
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )

    # ⚡ ACT 2
    mission_control.try_click_disabled_button(mission_control.cassandra_launch_btn)

    # ✅ ASSERT 2
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )


@allure.id("CAS-08")
@allure.title("📡 Телеметрия на приветственном экране")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_displayed_on_welcome_screen(dashboard_page_aurora):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Проверить: Проверить текст телеметрии до
    нажатия "Plan Mission" - "AURORA, SYSTEMS NOMINAL. STANDING BY."
    3. Проверить: цвет телеметрии - зеленый.
    """

    # ⚡ ACT
    mission_control = MissionControlPage()
    mission_control.open()

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_SYSTEMS_NOMINAL
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-09")
@allure.title("📡 Телеметрия после запуска визарда")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_wizard_launch(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Проверить: текст телеметрии - "AURORA, FILL IN MISSION DESTINATION."
    4. Проверить: цвет телеметрии - зеленый.
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_MISSION_DESTINATION
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-10")
@allure.title("📡 Телеметрия после заполнения Карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_card_1_fill(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карту 1.
    4. Проверить: текст телеметрии - "AURORA, CHOOSE YOUR MISSION DIRECTIVE."
    5. Проверить: цвет телеметрии - зеленый.
    """

    # ⚡ ACT
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_MISSION_DIRECTIVE
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-11")
@allure.title("📡 Телеметрия после заполнения Карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_card_2_fill(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Проверить: текст телеметрии - "AURORA, CHOOSE YOUR MISSION VESSEL."
    5. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )

    # ⚡ ACT
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_MISSION_VESSEL
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-12")
@allure.title("📡 Телеметрия после заполнения Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_card_3_fill(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Проверить: текст телеметрии - "AURORA, CHOOSE YOUR MISSION CONFIGURATION."
    5. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_MISSION_CONFIGURATION
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-13")
@allure.title("📡 Телеметрия после заполнения Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_card_4_fill(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-4.
    4. Проверить: текст телеметрии - "AURORA, PROCEED TO TRAJECTORY CALCULATION."
    5. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_TRAJECTORY_CALCULATION
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-14")
@allure.title("📡 Телеметрия после заполнения Карты 5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_telemetry_after_card_5_fill(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-5.
    4. Проверить: текст телеметрии - "AURORA, ALL SYSTEMS READY. PRESS CASSANDRA TO LAUNCH."
    5. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ⚡ ACT
    mission_control.fill_card_5()

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.system_telemetry, data.GREEN_TELEMETRY_PRESS_TO_LAUNCH
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-15")
@allure.title("🎨 Цветовая индикация двигателей ≤0.5c")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_engine_color_at_speed_le_0_5c(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Открыть Карту 3, выбрать двигатель со скоростью ≤0.5c.
    5. Проверить: рамка инфо-блока двигателя синяя (rgba(77, 166, 255, 0.8)).
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_COLONIZATION)

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.select_drive_type(drive_name=data.DRIVE_GENESIS)

    # ✅ ASSERT
    mission_control.verify_element_color(
        mission_control.modal_card_3_engine_info_container,
        color_name="blue",
        check_border=True,
    )


@allure.id("CAS-16")
@allure.title("🎨 Цветовая индикация двигателей >0.8c")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_engine_color_over_0_8c(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Открыть Карту 3, выбрать двигатель со скоростью >0.8c.
    5. Проверить: рамка инфо-блока двигателя красная (rgba(255, 77, 77, 0.8)).
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.select_drive_type(drive_name=data.DRIVE_ANTIMATTER)

    # ✅ ASSERT
    mission_control.verify_element_color(
        mission_control.modal_card_3_engine_info_container,
        color_name="bright_red",
        check_border=True,
    )


@allure.id("CAS-17")
@allure.title("📐 Проверка минимально возможного % успеха")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_success_formula_minimum_percentage(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Открыть карту 4, заполнить Basic Sensors/Minimal Shields/Control Programmed.
    5. Проверить: успех - "40%".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_D_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_config_orb(data.ORB_SENSORS_BASIC)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_MINIMAL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_PROGRAMMED)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_total_success, "40%")


@allure.id("CAS-18")
@allure.title("📐 Проверка максимального шанса успеха")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_success_formula_max_chance_upper_clamp(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Открыть карту 4, заполнить Deep Scan/Full Shields/Control AI CASSANDRA.
    5. Проверить: успех - "100%".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_D_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_config_orb(data.ORB_SENSORS_DEEP)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_FULL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_AI)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_total_success, "100%")


@allure.id("CAS-19")
@allure.title("📐 Проверка формулы Success со смешанными модификаторами")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_success_formula_mixed_modifiers(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Открыть карту 4, заполнить Deep Scan/Minimal Shields/Control Programmed.
    5. Проверить: успех - "60%".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_D_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_config_orb(data.ORB_SENSORS_DEEP)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_MINIMAL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_PROGRAMMED)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_total_success, "60%")


@allure.id("CAS-20")
@allure.title("📐 Проверка минимально возможной скорости")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_speed_formula_minimum_possible_speed(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Заполнить карту 3 - двигатель 0.5с - ION DRIVE.
    5. Открыть карту 4, заполнить Deep Scan/Full Shields/Control AI CASSANDRA.
    6. Проверить: скорость "0.35c".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_D_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_config_orb(data.ORB_SENSORS_DEEP)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_FULL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_AI)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_total_speed, "0.35c")


@allure.id("CAS-21")
@allure.title("📐 Проверка максимально возможной скорости")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_speed_formula_maximum_possible_speed(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-2.
    4. Заполнить карту 3 - двигатель 0.9с - ANTIMATTER PULSE.
    5. Открыть карту 4, заполнить Basic Sensors/Minimal Shields/Control Programmed.
    6. Проверить: скорость "0.90c".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_D_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)

    # ⚡ ACT
    mission_control.click_card(4)
    mission_control.click_start_config_btn()
    mission_control.click_config_orb(data.ORB_SENSORS_BASIC)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_MINIMAL)
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_PROGRAMMED)

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_4_total_speed, "0.90c")


@allure.id("CAS-22")
@allure.title("📐 Проверка пересчёта Flight Time")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_flight_time_recalculation(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карту 1 - TAU CETI/TAU CETI F.
    4. Заполнить карту 2 - ORBITAL.
    5. Заполнить карту 3 - ANTIMATTER PULSE.
    6. Заполнить карту 4 - Basic Sensors/Minimal Shields/Control Programmed.
    7. Открыть карту 5 и выполнить расчет траектории.
    8. Проверить: итоговое время полета = "15y 3m 6d".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ⚡ ACT
    mission_control.click_card(5)
    mission_control.click_trajectory_zone()

    # ✅ ASSERT
    mission_control.verify_text(mission_control.modal_card_5_time_value, "15y 3m 6d")


@allure.id("CAS-23")
@allure.title("💾 Сохранение состояния при F5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_state_persistence_on_f5(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Нажать на кнопку F5.
    5. Проверить: после перезагрузки Карты 1-3 восстановлены с данными.
    6. Проверить: карта 4 - разблокирована.
    7. Проверить: карта 5 - заблокирована.
    8. Проверить: текст телеметрии - AURORA, CHOOSE YOUR MISSION CONFIGURATION.
    9. Проверить: цвет телеметрии - зеленый.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)

    # ⚡ ACT
    mission_control.click_refresh_page()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TAU_CETI_F_NAME,
            mission_control.card_2_directive_name: data.DIRECTIVE_ORBITAL,
            mission_control.card_3_engine_name: data.DRIVE_ANTIMATTER,
            mission_control.card_4_title: data.CARD_4_TITLE,
            mission_control.card_5_title: data.CLASSIFIED,
            mission_control.system_telemetry: data.GREEN_TELEMETRY_MISSION_CONFIGURATION,
        }
    )
    mission_control.verify_telemetry_color_with_cassandra(green=True)


@allure.id("CAS-24")
@allure.title("️️🛡️ Защита от повторного запуска через F5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_protection_against_relaunch_on_f5(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-5.
    4. Нажать на кнопку "Cassandra".
    5. Дождаться появления Post Launch Screen.
    6. Нажать F5.
    7. Проверить: после перезагрузки сразу показывается Post Launch Screen.
    8. Проверить: контейнер телеметрии скрыт.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_cassandra_btn()
    mission_control.skip_animation_and_video()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        {
            mission_control.launch_container: "visible",
            mission_control.system_telemetry: "hidden",
        }
    )


@allure.id("CAS-25")
@allure.title("️️🔒 Блокировка CASSANDRA после окончания видео")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.states
def test_cassandra_btn_disabled_after_video_ends(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить Карты 1-5.
    4. Нажать на кнопку "Cassandra".
    5. Дождаться появления Post Launch Screen.
    6. Проверить: кнопка "CASSANDRA" заблокирована.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_cassandra_btn()
    mission_control.skip_animation_and_video()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.cassandra_launch_btn, "disabled"
    )
