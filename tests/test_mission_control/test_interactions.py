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
    2. Проверить: контейнер Welcome Container отображается и содержит текст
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
    mission_control.fill_arrival_system(data.TAU_CETI_NAME_MC)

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
    mission_control.fill_arrival_system(data.TRAPPIST_1_NAME_MC)
    mission_control.fill_arrival_planet(data.TRAPPIST_1E_NAME_MC)

    # ✅ ASSERT
    mission_control.verify_element_color(
        mission_control.modal_card_1_cis_value, "green", check_color=True
    )
    mission_control.verify_text(
        {
            mission_control.modal_card_1_circle_target_label: data.TRAPPIST_1E_NAME,
            mission_control.modal_card_1_cis_value: "77.0%",
            mission_control.modal_card_1_distance_value: "39.5 ly",
            mission_control.modal_card_1_flight_time_value: "91y 9m 28d",
        }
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
    mission_control.fill_arrival_system(data.TRAPPIST_1_NAME_MC)
    mission_control.fill_arrival_planet(data.TRAPPIST_1H_NAME_MC)
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TRAPPIST_1H_NAME,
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
    mission_control.fill_directive(expedition=True)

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
    mission_control.fill_directive(orbital=True)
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
    6. Проверить: поле "Vessel Type" заполнено автоматически значением "ORBITAL".
    7. Проверить: поле "Vessel Name" заполнено автоматически значением "HORIZON".
    8. Проверить: инфо контейнер двигателя содержит текст "Please select Drive Type"
    9. Проверить: селект "Drive Type" содержит доступные
    двигатели "ION DRIVE", "PLASMA DRIVE", "ANTIMATTER PULSE".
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
            mission_control.modal_card_3_vessel_type: data.DIRECTIVE_ORBITAL,
            mission_control.modal_card_3_vessel_name: data.VESSEL_HORIZON,
            mission_control.modal_card_3_engine_info_text: data.ENGINE_INFO_PLACEHOLDER,
        }
    )
    mission_control.verify_select_options(
        mission_control.modal_card_3_engine_select,
        [
            data.DRIVE_ION,
            data.DRIVE_PLASMA,
            data.DRIVE_ANTIMATTER,
        ],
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
    mission_control.fill_drive_type(drive_name=data.DRIVE_PLASMA)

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
    mission_control.fill_drive_type(data.DRIVE_GENESIS)
    mission_control.click_accept_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_3_vessel_name: data.VESSEL_PANGAEA,
            mission_control.card_3_status: data.CARD_STATUS,
        }
    )
    mission_control.verify_session_storage_key(data.VESSEL_CARD_KEY)


@allure.id("CAS-10")
@allure.title("🚫 Попытка редактирования Карты 1 без зависимых ключей")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
def test_edit_card_1_without_dependent_keys(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1.
    4. Открыть Карту 1 и изменить поле "ARRIVAL PLANET".
    5. Нажать на кнопку "Save".
    6. Проверить: модалка Reset Confirm Modal не показывается.
    7. Проверить: карта 1 обновляется.
    8. Проверить: карта 2 остается разблокированной.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )

    # ⚡ ACT
    mission_control.click_cards(card_1=True)
    mission_control.fill_arrival_planet(data.TRAPPIST_1G_NAME_MC)
    mission_control.click_save_btn()

    # ✅ ASSERT
    mission_control.verify_element_state(
        mission_control.error_modal_overlay, is_visible=False
    )
    mission_control.verify_element_state(mission_control.card_2_lock, is_visible=False)
    mission_control.verify_text(
        mission_control.card_1_planet_name, expected_text=data.TRAPPIST_1G_NAME
    )


# - **CAS-10: Попытка редактирования Карты 1 без зависимых ключей**

# - Переход: Перейти на страницу mission-control.html.

# - Действие: Нажать "Plan Mission". Заполнить только Карту 1, открыть её снова, изменить планету, нажать "Save".

# - Ожидаемый результат:

# - Reset Confirm Modal не показывается (нет зависимых ключей).

# - Карта 1 обновляется.

# - Карта 2 остаётся разблокированной.
