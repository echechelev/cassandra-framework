import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🌌 Отображение приветственного экрана")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_welcome_screen_visibility(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Проверить: контейнер Welcome Container отображается
       и содержит текст "Welcome to Mission Control..."
    3. Проверить: кнопка "Plan Mission" активна.
    4. Проверить: wizard Cards Container скрыт.
    """

    # ✅ ASSERT: Проверяем инварианты стартового экрана
    mission_control.verify_text(mission_control.welcome_text, data.WELCOME_TEXT)
    mission_control.verify_element_state(mission_control.plan_mission_btn, "enabled")
    mission_control.verify_element_visibility(mission_control.wizard_cards, "hidden")


@allure.id("CAS-02")
@allure.title("🎬 Запуск визарда через кнопку Plan Mission")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_start_wizard_by_clicking_plan_mission(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Проверить: текст "Welcome" скрывается.
    4. Проверить: wizard Cards Container появляется.
    5. Проверить: карточка 1 активна, заголовок "Mission Destination".
    6. Проверить: карточки 2-5 заблокированы, заголовок "CLASSIFIED".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        {
            mission_control.wizard_cards: "visible",
            mission_control.welcome_text: "hidden",
            mission_control.card_1_lock: "hidden",
            mission_control.card_2_lock: "visible",
            mission_control.card_3_lock: "visible",
            mission_control.card_4_lock: "visible",
            mission_control.card_5_lock: "visible",
        }
    )
    mission_control.verify_text(
        {
            mission_control.card_1_title: data.CARD_1_TITLE,
            mission_control.card_2_title: data.CLASSIFIED,
            mission_control.card_3_title: data.CLASSIFIED,
            mission_control.card_4_title: data.CLASSIFIED,
            mission_control.card_5_title: data.CLASSIFIED,
        }
    )


@allure.id("CAS-03")
@allure.title("🗺️ Открытие модалки Карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_open_destination_card_1_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1.
    4. Проверить: открывается модалка с текстом "SELECT MISSION DESTINATION".
    5. Проверить: видны селекторы "Arrival System" и "Arrival Planet".
    6. Проверить: текст в инфо блоке содержит "Attention: The flight time shown"
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.modal_card_1_title: data.CARD_1_MODAL_TITLE,
            mission_control.modal_card_1_warning_text: data.CARD_1_WARNING_TEXT,
        }
    )
    mission_control.verify_element_visibility(
        {
            mission_control.modal_card_1_system_select: "visible",
            mission_control.modal_card_1_planet_select: "visible",
        }
    )


@allure.id("CAS-04")
@allure.title("🔓 Выбор системы разблокирует список планет")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_select_system_to_unlock_planet_dropdown(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1.
    4. В поле "Arrival system", выбрать систему "Tau Ceti".
    5. Проверить: поле Select "Arrival Planet" разблокируется.
    6. Проверить: Появляются планеты системы "Tau Ceti".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.select_arrival_system(data.TAU_CETI_NAME_MC)

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.modal_card_1_planet_select, "enabled"
    )
    mission_control.verify_select_options(
        mission_control.modal_card_1_planet_select,
        [
            data.TAU_CETI_E_NAME_MC,
            data.TAU_CETI_F_NAME_MC,
            data.TAU_CETI_G_NAME_MC,
            data.TAU_CETI_H_NAME_MC,
        ],
    )


@allure.id("CAS-05")
@allure.title("🪐 Выбор планеты заполняет инфо-блок")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_select_planet_populates_info_block(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1.
    4. В поле "Arrival system", выбрать систему "TRAPPIST-1".
    5. В поле "Arrival planet", выбрать планету "TRAPPIST-1E".
    6. Проверить: CIS Index заполняется значением из '77.0%'.
    7. Проверить: цвет значения CIS - зеленый.
    8. Проверить: distance заполняется значением '39.5 ly'.
    9. Проверить: flight Time заполняется значением '91y 9m 28d'.
    10. Проверить: схема маршрута показывает "TRAPPIST-1E".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.select_arrival_system(data.TRAPPIST_1_NAME_MC)
    mission_control.select_arrival_planet(data.TRAPPIST_1E_NAME_MC)

    # ✅ ASSERT
    mission_control.verify_element_color(
        mission_control.modal_card_1_cis_value, "green", check_color=True
    )
    mission_control.verify_text(
        mission_control.modal_card_1_circle_target_label,
        data.TRAPPIST_1E_NAME,
    )
    mission_control.verify_card_1_totals(
        expected_cis="77.0%",
        expected_distance="39.5 ly",
        expected_flight_time="91y 9m 28d",
    )


@allure.id("CAS-06")
@allure.title("💾 Успешное сохранение Карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_save_card_1(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1.
    4. В поле "Arrival system", выбрать систему "TRAPPIST-1".
    5. В поле "Arrival planet", выбрать планету "TRAPPIST-1H".
    6. Нажать на кнопку "Accept".
    7. Проверить: карта 1 показывает название планеты "TRAPPIST-1H".
    8. Проверить: Карта 1 показывает статус "TARGET ACQUIRED".
    9. Проверить: в sessionStorage появляется ключ "DestinationCard1".
    """

    # ⚡ ACT
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.select_arrival_system(data.TRAPPIST_1_NAME_MC)
    mission_control.select_arrival_planet(data.TRAPPIST_1H_NAME_MC)
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TRAPPIST_1_NAME,
            mission_control.card_1_status: data.CARD_STATUS,
        }
    )
    mission_control.verify_session_storage_key(data.DESTINATION_CARD_KEY)


@allure.id("CAS-07")
@allure.title("🗺️ Открытие модалки Карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_open_directive_card_2_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Кликнуть по карте 2.
    5. Проверить: открывается модалка карты 2 с заголовком "Mission Directive".
    6. Проверить: видны 3 директивы (Orbital, Expedition, Colonization).
    7. Проверить: инфо-блок показывает "Please select Mission Directive".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.ALPHA_CENTAURI_NAME_MC, planet_name=data.PROXIMA_B_NAME_MC
    )

    # ⚡ ACT
    mission_control.click_card(2)

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.modal_card_2_title: data.CARD_2_TITLE,
            mission_control.modal_card_2_type_orbital: data.DIRECTIVE_ORBITAL,
            mission_control.modal_card_2_type_expedition: data.DIRECTIVE_EXPEDITION,
            mission_control.modal_card_2_type_colonization: data.DIRECTIVE_COLONIZATION,
            mission_control.modal_card_2_info_text: data.CARD_2_INFO_TEXT,
        }
    )


@allure.id("CAS-08")
@allure.title("🛰️ Выбор директивы обновляет инфо-блок")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_selecting_directive_refreshes_info_block(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Открыть карту 2 и выбрать директиву "Expedition".
    5. Проверить: инфо-блок показывает описание "CREWED EXPEDITION" с соответствующим текстом.
    6. Проверить: Выбранная директива подсвечивается (класс directive-selected на круге).
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )

    # ⚡ ACT
    mission_control.click_card(2)
    mission_control.click_directive(expedition=True)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.modal_card_2_info_text,
        data.INFO_TEXT_EXPEDITION,
    )
    mission_control.verify_element_has_class(
        mission_control.modal_card_2_directive_expedition_circle, "directive-selected"
    )


@allure.id("CAS-09")
@allure.title("💾 Успешное сохранение Карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_save_card_2(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Открыть форму Карты 2.
    5. Выбрать директиву "ORBITAL".
    6. Нажать на кнопку "Accept".
    7. Проверить: карта 2 показывает выбранную директиву.
    8. Проверить: карта 2 показывает статус "TARGET ACQUIRED".
    9. Проверить: в sessionStorage появляется ключ "DirectiveCard2".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TEEGARDEN_NAME_MC, planet_name=data.TEEGARDEN_B_NAME_MC
    )

    # ⚡ ACT
    mission_control.click_card(2)
    mission_control.click_directive(orbital=True)
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_2_directive_name: data.DIRECTIVE_ORBITAL,
            mission_control.card_2_status: data.CARD_STATUS,
        }
    )
    mission_control.verify_session_storage_key(data.DIRECTIVE_CARD_KEY)


@allure.id("CAS-10")
@allure.title("🗺️ Открытие модалки Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_open_vessel_card_3_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Заполнить карту 2 - "ORBITAL"
    5. Открыть форму Карты 3.
    6. Проверить: открывается модалка с текстом "MISSION VESSEL".
    7. Проверить: поле "Vessel Type" заполнено автоматически значением "ORBITAL".
    8. Проверить: поле "Vessel Name" заполнено автоматически значением "HORIZON".
    9. Проверить: инфо контейнер двигателя содержит текст "Please select Drive Type"
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT
    mission_control.click_card(3)

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.modal_card_3_title: data.CARD_3_MODAL_TITLE,
            mission_control.modal_card_3_vessel_type: data.DIRECTIVE_ORBITAL,
            mission_control.modal_card_3_vessel_name: data.VESSEL_HORIZON,
            mission_control.modal_card_3_engine_info_text: data.ENGINE_INFO_PLACEHOLDER,
        }
    )


@allure.id("CAS-11")
@allure.title("🚀 Выбор двигателя обновляет спидометр и описание")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_drive_selection_updates_speedometer_and_description(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Заполнить карту 2 - "EXPEDITION"
    5. Открыть картy 3 и выбрать тип двигателя "PLASMA DRIVE".
    6. Проверить: описание двигателя изменяется на "Advanced plasma thruster generating".
    7. Проверить: цвет рамки описания двигателя становится золотистым.
    8. Проверить: стрелка спидометра переходит на отметку "0.6".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_E_NAME_MC
    )
    mission_control.fill_card_2(data.DIRECTIVE_EXPEDITION)

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.select_drive_type(drive_name=data.DRIVE_PLASMA)

    # ✅ ASSERT
    mission_control.verify_text(
        mission_control.modal_card_3_engine_info_text, data.ENGINE_INFO_PLASMA
    )
    mission_control.verify_element_color(
        mission_control.modal_card_3_engine_info_container,
        color_name="gold",
        check_border=True,
    )
    mission_control.verify_speed_needle_by_speed(data.SPEED_PLASMA)


@allure.id("CAS-12")
@allure.title("💾 Успешное сохранение Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_save_card_3(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1 и 2.
    4. Открыть форму Карты 3.
    5. Выбрать тип двигателя "GENESIS CORE".
    6. Нажать на кнопку "Accept".
    7. Проверить: карта 3 показывает имя корабля.
    8. Проверить: карта 3 показывает статус "TARGET ACQUIRED".
    9. Проверить: в sessionStorage появляется ключ "VesselCard3".
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.EPSILON_ERIDANI_NAME_MC,
        planet_name=data.EPSILON_ERIDANI_C_NAME_MC,
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_COLONIZATION)

    # ⚡ ACT
    mission_control.click_card(3)
    mission_control.select_drive_type(data.DRIVE_GENESIS)
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_3_vessel_name: data.VESSEL_PANGAEA,
            mission_control.card_3_status: data.CARD_STATUS,
        }
    )
    mission_control.verify_session_storage_key(data.VESSEL_CARD_KEY)


@allure.id("CAS-13")
@allure.title("🗺️ Открытие модалок Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_open_vessel_card_4_modals(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-3.
    4. Открыть форму Карты 4.
    5. Нажать на кнопку "START CONFIGURATION".
    6. Шаг 1: Выбрать значение сканеров и нажать кнопку "NEXT".
    7. Проверить: Открывается модалка с заголовком "Sensor Array".
       Видны 3 шара визарда сенсоров, виден контейнер скорости и успеха.
    8. Шаг 2: Выбрать значение щитов и нажать кнопку "NEXT".
    9. Проверить: Открывается модалка с заголовком "Shield Systems".
       Видны 3 шара визарда щитов, виден контейнер скорости и успеха.
    10. Шаг 3: Выбрать значение систем полета.
    11. Проверить: Открывается модалка с заголовком "Flight Control System".
        Видны 3 шара визарда систем полета, виден контейнер скорости и успеха.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_PLASMA)

    # ⚡ ACT 1: Открываем первую модалку карты 4
    mission_control.click_card(4)
    mission_control.click_start_config_btn()

    # ✅ ASSERT 1: Проверяем модалку шага 1
    mission_control.verify_text(mission_control.modal_card_4_title, data.TITLE_SENSOR)
    mission_control.verify_element_visibility(
        {
            mission_control.modal_card_4_sensors_basic: "visible",
            mission_control.modal_card_4_sensors_standard: "visible",
            mission_control.modal_card_4_sensors_deep: "visible",
            mission_control.modal_card_4_total_container: "visible",
        }
    )

    # ⚡ ACT 2: Открываем вторую модалку карты 4
    mission_control.click_config_orb(data.ORB_SENSORS_DEEP)
    mission_control.click_next_btn()

    # ✅ ASSERT 2: Проверяем модалку шага 2
    mission_control.verify_text(mission_control.modal_card_4_title, data.TITLE_SHIELD)
    mission_control.verify_element_visibility(
        {
            mission_control.modal_card_4_shields_minimal: "visible",
            mission_control.modal_card_4_shields_medium: "visible",
            mission_control.modal_card_4_shields_full: "visible",
            mission_control.modal_card_4_total_container: "visible",
        }
    )

    # ⚡ ACT 3: Открываем третью модалку карты 4
    mission_control.click_config_orb(data.ORB_SHIELDS_FULL)
    mission_control.click_next_btn()

    # ✅ ASSERT 3: Проверяем модалку шага 3
    mission_control.verify_text(mission_control.modal_card_4_title, data.TITLE_FLIGHT)
    mission_control.verify_element_visibility(
        {
            mission_control.modal_card_4_control_programmed: "visible",
            mission_control.modal_card_4_control_adaptive: "visible",
            mission_control.modal_card_4_control_ai: "visible",
            mission_control.modal_card_4_total_container: "visible",
        }
    )


@allure.id("CAS-14")
@allure.title("🗺️ Интерактивные шаги конфигурации Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_card_4_wizard_steps_interaction(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать "Plan Mission".
    3. Заполнить Карты 1-3.
    4. Кликнуть по Карточке 4.
    5. Нажать на кнопку "START CONFIGURATION".
    6. Шаг 1: Выбрать значение сканеров.
    7. Проверить: Выбранный шар сканеров подсвечивается,
       контейнеры скорости (Speed) и успеха (Success) пересчитываются, кнопка "NEXT" видна.
    8. Нажать кнопку "NEXT".
    9. Шаг 2: Выбрать значение щитов.
    10. Проверить: Выбранный шар щитов подсвечивается, скорость и успех пересчитываются,
        кнопки "Back" и "NEXT" видны.
    11. Нажать кнопку "NEXT".
    12. Шаг 3: Выбрать значение систем полета.
    13. Проверить: Выбранный шар систем полета подсвечивается,
        скорость и успех пересчитываются, кнопки "Back" и "Accept" видны.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TEEGARDEN_NAME_MC, planet_name=data.TEEGARDEN_B_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_COLONIZATION)
    mission_control.fill_card_3(drive_name=data.DRIVE_GENESIS)

    mission_control.click_card(4)
    mission_control.click_start_config_btn()

    # ⚡ ШАГ 1: СЕНСОРЫ
    mission_control.click_config_orb(data.ORB_SENSORS_STANDARD)

    # ✅ ASSERT 1
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_sensors_standard, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.29c", expected_success="57%")
    mission_control.verify_element_visibility(mission_control.next_btn, "visible")

    # ⚡ ШАГ 2: ЩИТЫ
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_SHIELDS_MEDIUM)

    # ✅ ASSERT 2
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_shields_medium, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.27c", expected_success="64%")
    mission_control.verify_element_visibility(
        {
            mission_control.back_btn: "visible",
            mission_control.next_btn: "visible",
        }
    )

    # ⚡ ШАГ 3: КОНТРОЛЬ
    mission_control.click_next_btn()
    mission_control.click_config_orb(data.ORB_CONTROL_ADAPTIVE)

    # ✅ ASSERT 3
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_control_adaptive, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.26c", expected_success="70%")
    mission_control.verify_element_visibility(
        {
            mission_control.back_btn: "visible",
            mission_control.accept_btn: "visible",
        }
    )


@allure.id("CAS-15")
@allure.title("💾 Успешное сохранение Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_save_card_4(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-3.
    4. Открыть форму Карты 4.
    5. Нажать на кнопку "START CONFIGURATION".
    6. Пройти все 3 шага карты 4 и нажать кнопку "Accept"
    7. Проверить: карта 4 показывает сенсоры/щиты/контроль.
    8. Проверить: карта 4 показывает статус "TARGET ACQUIRED".
    9. Проверить: в sessionStorage появляется ключ ConfigurationCard4.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TEEGARDEN_NAME_MC, planet_name=data.TEEGARDEN_B_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_COLONIZATION)
    mission_control.fill_card_3(drive_name=data.DRIVE_GENESIS)

    # ⚡ ACT
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )
    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_4_configuration: "STD/MEDIUM/ADAPT",
            mission_control.card_4_status: data.CARD_STATUS,
        }
    )
    mission_control.verify_session_storage_key(data.CONFIGURATION_CARD_KEY)


@allure.id("CAS-16")
@allure.title("🗺️ Открытие модалок Карты 5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_open_vessel_card_5_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-4.
    4. Открыть форму Карты 5.
    5. Проверить: открывается модалка с заголовком "Mission Trajectory".
    6. Проверить: видна надпись "CLICK to CALCULATE".
    7. Проверить: виден контейнер итогов.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_EXPEDITION)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )

    # ⚡ ACT
    mission_control.click_card(5)

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.modal_card_5_title: data.CARD_5_MODAL_TITLE,
            mission_control.modal_card_5_click_hint: data.CLICK_TITLE,
        }
    )
    mission_control.verify_element_visibility(
        mission_control.modal_card_5_data_block, "visible"
    )


@allure.id("CAS-17")
@allure.title("🚀 Клик по маршруту считает финальный итог данных")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_calculate_trajectory_via_route_click(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-4.
    4. Открыть форму Карты 5.
    5. Кликнуть по видимой зоне маршрута.
    6. Проверить: надпись 'CLICK TO CALCULATE' исчезает.
    7. Проверить: счётчики Speed/Time/Success заполняются итоговыми значениями.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_EXPEDITION)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )

    # ⚡ ACT
    mission_control.click_card(5)
    mission_control.click_trajectory_zone()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.modal_card_5_click_hint, "hidden"
    )
    mission_control.verify_card_5_data(
        expected_speed="0.34c", expected_time="40y 4m 27d", expected_success="70%"
    )


@allure.id("CAS-18")
@allure.title("💾 Успешно сохранение Карты 5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_save_card_5(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-4.
    4. Открыть форму Карты 5.
    5. Кликнуть по видимой зоне маршрута и расчитать траекторию.
    6. Нажать на кнопку "Accept".
    7. Проверить: карточка 5 показывает название планеты "TAU_CETI_F".
    8. Проверить: карточка 5 показывает статус "TARGET ACQUIRED".
    9. Проверить: в sessionStorage появляется ключ TrajectoryCard5.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TAU_CETI_NAME_MC, planet_name=data.TAU_CETI_F_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_EXPEDITION)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_STANDARD,
        shields=data.ORB_SHIELDS_MEDIUM,
        control=data.ORB_CONTROL_ADAPTIVE,
    )

    # ⚡ ACT
    mission_control.click_card(5)
    mission_control.click_trajectory_zone()
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_5_planet_name: data.TAU_CETI_F_NAME,
            mission_control.card_5_status: data.CARD_STATUS,
        }
    )

    mission_control.verify_session_storage_key(data.TRAJECTORY_CARD_KEY)


@allure.id("CAS-19")
@allure.title("📝 Успешное редактирование Карты 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_edit_card_1(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карту 1.
    4. Поднять Карту 1 на редактирование.
    5. Проверить: кнопка "Accept" скрыта, отображается кнопка "Save"
    6. Изменить карту 1 - TAU-CETI/TAU-CETI-F.
    7. Нажать кнопку "Save"
    8. Проверить: карточка 1 показывает новое имя планеты "TAU CETI F".
    9. Проверить: ключ "DestinationCard1", сохраняет новые данные.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )

    # ⚡ ACT 1
    mission_control.click_edit_card(1)

    # ✅ ASSERT 1
    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )

    # ⚡ ACT 2
    mission_control.edit_arrival_system(data.TAU_CETI_NAME_MC)
    mission_control.edit_arrival_planet(data.TAU_CETI_F_NAME_MC)
    mission_control.click_save_btn()

    # ✅ ASSERT 2
    mission_control.verify_text(
        mission_control.card_1_planet_name, data.TAU_CETI_F_NAME
    )
    mission_control.verify_session_storage_content("DestinationCard1", data.EDIT_CARD_1)


@allure.id("CAS-20")
@allure.title("📝 Успешное редактирование Карты 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_edit_card_2(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1 и 2.
    4. Поднять Карту 2 на редактирование.
    5. Проверить: кнопка "Accept" скрыта, отображается кнопка "Save"
    6. Изменить директиву Карты 2 на "EXPEDITION".
    7. Проверить: описание директивы меняется на "CREWED EXPEDITION:...".
    8. Нажать кнопку "Save"
    9. Проверить: карточка 2 показывает новую директиву.
    10. Проверить: ключ "DirectiveCard2" сохраняет новые данные.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)

    # ⚡ ACT 1
    mission_control.click_edit_card(2)

    # ✅ ASSERT 1
    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )

    # ⚡ ACT 2
    mission_control.click_edit_directive(expedition=True)

    # ✅ ASSERT 2
    mission_control.verify_text(
        mission_control.modal_card_2_info_text, data.INFO_TEXT_EXPEDITION
    )

    # ⚡ ACT 3
    mission_control.click_save_btn()

    # ✅ ASSERT 3
    mission_control.verify_text(
        mission_control.card_2_directive_name, data.DIRECTIVE_EXPEDITION
    )
    mission_control.verify_session_storage_content("DirectiveCard2", data.EDIT_CARD_2)


@allure.id("CAS-21")
@allure.title("📝 Успешное редактирование Карты 3")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_edit_card_3(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-3.
    4. Поднять Карту 3 на редактирование.
    5. Проверить: кнопка "Accept" скрыта, отображается кнопка "Save"
    6. Изменить двигатель Карты 3 на "PLASMA DRIVE".
    7. Проверить: описание двигателя меняется на "Advanced plasma thruster generating".
    8. Нажать кнопку "Save"
    9. Проверить: карточка 3 показывает новое название двигателя.
    10. Проверить: ключ "VesselCard3" сохраняет новые данные.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)

    # ⚡ ACT 1
    mission_control.click_edit_card(3)

    # ✅ ASSERT 1
    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )

    # ⚡ ACT 2
    mission_control.edit_drive_type(data.DRIVE_PLASMA)

    # ✅ ASSERT 2
    mission_control.verify_text(
        mission_control.modal_card_3_engine_info_text, data.ENGINE_INFO_PLASMA
    )

    # ⚡ ACT 3
    mission_control.click_save_btn()

    # ✅ ASSERT 3
    mission_control.verify_text(mission_control.card_3_engine_name, data.DRIVE_PLASMA)
    mission_control.verify_session_storage_content("VesselCard3", data.EDIT_CARD_3)


@allure.id("CAS-22")
@allure.title("📝 Успешное редактирование Карты 4")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_edit_card_4(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-4.
    4. Поднять Карту 4 на редактирование.
    5. Шаг 1: выбрать новое значение сенсоров "Standard Array".
    6. Проверить: выбраный орб сенсоры подсвечивается, данные скорости и успеха пересчитываются.
    7. Нажать на кнопку "Next".
    8. Шаг 2: выбрать новое значение щитов "Medium Shields".
    9. Проверить: выбранный орб щиты подсвечивается, данные скорости и успеха пересчитываются.
    10. Нажать на кнопку "Next".
    11. Шаг 3: выбрать новое значение контроля "Adaptive AI".
    12. Проверить: выбранный орб контроля подсвечивается, данные скорости и успеха пересчитываются.
    13. Проверить: кнопка "Accept" скрыта, отображается кнопка "Save"
    14. Нажать кнопку "Save"
    15. Проверить: карточка 4 показывает новые данные выбранных модификаторов.
    16. Проверить: ключ "ConfigurationCard4" сохраняет новые данные.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ION)
    mission_control.fill_card_4(
        sensors=data.ORB_SENSORS_BASIC,
        shields=data.ORB_SHIELDS_MINIMAL,
        control=data.ORB_CONTROL_PROGRAMMED,
    )

    # ⚡ ACT 1: Редактирование "Sensor Array"
    mission_control.click_edit_card(4)
    mission_control.edit_config_orb(data.ORB_SENSORS_STANDARD)

    # ✅ ASSERT 1: Проверяем подсветку орба и пересчет параметров
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_sensors_standard, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.48c", expected_success="50%")

    # ⚡ ACT 2: Редактирование "Shield Systems"
    mission_control.click_next_btn()
    mission_control.edit_config_orb(data.ORB_SHIELDS_MEDIUM)

    # ✅ ASSERT 2: Проверяем подсветку орба и пересчет параметров
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_shields_medium, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.46c", expected_success="60%")

    # ⚡ ACT 3: Редактирование "Flight Control System"
    mission_control.click_next_btn()
    mission_control.edit_config_orb(data.ORB_CONTROL_ADAPTIVE)

    # ✅ ASSERT 3: Проверяем подсветку орба и пересчет параметров
    mission_control.verify_element_has_class(
        mission_control.modal_card_4_control_adaptive, "active", check_parent=True
    )
    mission_control.verify_card_4_totals(expected_speed="0.42c", expected_success="70%")

    # ✅ ASSERT 4: Проверяем кнопка "Accept" скрыта, отображается кнопка "Save"
    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )

    # ⚡ ACT 4: Нажимаем кнопку "Save"
    mission_control.click_save_btn()

    # ✅ ASSERT 5: Проверяем новые данные орбов и ключ в SessionStorage
    mission_control.verify_text(
        mission_control.card_4_configuration, "STD/MEDIUM/ADAPT"
    )
    mission_control.verify_session_storage_content(
        "ConfigurationCard4", data.EDIT_CARD_4
    )


@allure.id("CAS-23")
@allure.title("📝 Успешное редактирование Карты 5")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_successfully_edit_card_5(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить карты 1-5.
    4. Поднять Карту 5 на редактирование.
    5. Проверить: Данные траектории сохранили значение.
    6. Проверить: кнопка "Accept" скрыта, отображается кнопка "Save"
    7. Нажать кнопку "Save"
    8. Проверить: карточка 5 показывает название планеты.
    9. Проверить: ключ "TrajectoryCard5" сохраняет новые данные.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC, planet_name=data.TRAPPIST_1H_NAME_MC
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
    mission_control.click_edit_card(5)

    # ✅ ASSERT 1:
    mission_control.verify_card_5_data(
        expected_speed="0.5c", expected_time="91y 9m 28d", expected_success="40%"
    )

    mission_control.verify_element_visibility(
        {
            mission_control.accept_btn: "hidden",
            mission_control.save_btn: "visible",
        }
    )

    # ⚡ ACT 2
    mission_control.click_save_btn()

    # ✅ ASSERT 2
    mission_control.verify_text(
        mission_control.card_5_planet_name, data.TRAPPIST_1H_NAME
    )
    mission_control.verify_session_storage_content("TrajectoryCard5", data.EDIT_CARD_5)


@allure.id("CAS-24")
@allure.title("❌ Закрытие модалки ошибок")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_close_error_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1 и заполнить поле  "Arrival System".
    4. Нажать на кнопку "Accept".
    5. В открывшемся модальном окне ошибки, нажать на крестик закрытия.
    6. Проверить: модальное окно ошибки закрывается.
    """

    # 🎬 ARRANGE
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.select_arrival_system(data.TRAPPIST_1_NAME_MC)
    mission_control.click_accept_btn(check_disappeared=False)

    # ⚡ ACT
    mission_control.close_modal_error_btn.click()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.error_modal_overlay, "hidden"
    )


@allure.id("CAS-25")
@allure.title("❌ Закрытие модалки карты через кнопку Cancel")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.interactions
def test_cancel_closes_card_modal(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Открыть Карту 1 и заполнить поле  "Arrival System".
    4. Нажать на кнопку "Cancel".
    5. Проверить: модальное окно карты 1 закрывается.
    6. Проверить: ключ "DestinationCard1" не сохраняется в sessionStorage.
    """

    # 🎬 ARRANGE
    mission_control.click_plan_mission_btn()
    mission_control.click_card(1)
    mission_control.select_arrival_system(data.TRAPPIST_1_NAME_MC)

    # ⚡ ACT
    mission_control.click_cancel_btn()

    # ✅ ASSERT
    mission_control.verify_element_visibility(
        mission_control.card_modal_container, "hidden"
    )
    mission_control.verify_session_storage_key("DestinationCard1", False)
