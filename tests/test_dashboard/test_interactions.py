import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("💡 Динамическая подстановка данных в тултипы для 'AURORA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_tooltips_display_dynamic_data_aurora(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Навести курсор мыши 'ActionChains' на 'Role Panel' и 'User Panel'.
    5. Проверить: тултип 'Role Panel' отображает текст 'Access: Level 2'.
    6. Проверить: тултип 'User Panel' отображает текст 'ID: '884-2A'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()

    # ⚡ ACT
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ✅ ASSERT
    aurora.verify_tooltips_dynamic_data(data.USER_AURORA)


@allure.id("CAS-02")
@allure.title("💡 Динамическая подстановка данных в тултипы для 'ORION'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_tooltips_display_dynamic_data_orion(orion):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'ORION'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Навести курсор мыши 'ActionChains' на 'Role Panel' и 'User Panel'.
    5. Проверить: тултип 'Role Panel' отображает текст 'Access: Level 1'.
    6. Проверить: тултип 'User Panel' отображает текст 'ID: 001-1A'.
    """

    # 🎬 ARRANGE
    orion.click_uplink()

    # ⚡ ACT
    orion.wait_for_uplink_complete(data.CALLSIGN_ORION)

    # ✅ ASSERT
    orion.verify_tooltips_dynamic_data(data.USER_ORION)


@allure.id("CAS-03")
@allure.title("🚀 Динамическая подстановка данных в тултипы для 'NOVA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_tooltips_display_dynamic_data_nova(nova):
    """
    Сценарий:
    1. Перейти на страницу 'Signup Page' и создать пользователя 'Nova'.
    2. Выполнить авторизацию под пользователем 'NOVA'.
    3. Перейти на страницу 'Dashboard Page'.
    4. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    5. Навести курсор мыши 'ActionChains' на 'Role Panel' и 'User Panel'.
    6. Проверить: тултип 'Role Panel' отображает текст 'Access: Level 3'.
    7. Проверить: тултип 'User Panel' отображает текст 'ID: 512-3A'.
    """

    # 🎬 ARRANGE
    nova.click_uplink()

    # ⚡ ACT
    nova.wait_for_uplink_complete(data.CALLSIGN_NOVA)

    # ✅ ASSERT
    nova.verify_tooltips_dynamic_data(data.USER_NOVA)


@allure.id("CAS-04")
@allure.title("🚀 Динамическая подстановка данных в тултипы для 'KNOPA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_tooltips_display_dynamic_data_knopa(knopa):
    """
    Сценарий:
    1. Перейти на страницу 'Restore page' и восстановить доступ пользователю 'KNOPA'.
    2. Выполнить авторизацию под пользователем 'KNOPA'.
    3. Перейти на страницу 'Dashboard Page'.
    4. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    5. Навести курсор мыши 'ActionChains' на 'Role Panel' и 'User Panel'.
    6. Проверить: тултип 'Role Panel' отображает текст 'Access: Level 1'.
    7. ПРоверить: тултип 'User Panel' отображает текст 'ID: 769-1A'.
    """

    # 🎬 ARRANGE
    knopa.click_uplink()

    # ⚡ ACT
    knopa.wait_for_uplink_complete(data.CALLSIGN_KNOPA)

    # ✅ ASSERT
    knopa.verify_tooltips_dynamic_data(data.USER_KNOPA)


@allure.id("CAS-05")
@allure.title("🖱️ Hover-эффект кнопки Logout в активном состоянии")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_logout_button_hover_effect(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Навести курсор мыши на кнопку 'Logout Button'.
    5. Проверить: кнопка увеличивается в размере 'transform: scale 1.03'.
    6. Проверить: рамка и свечение становятся ярче. Курсор меняется на 'pointer'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()

    # ⚡ ACT
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ✅ ASSERT
    aurora.verify_hover_effects(
        aurora.logout_btn, "Logout", expected_scale=1.03, tolerance=0.05
    )


@allure.id("CAS-06")
@allure.title("🌌 Пост-активационная навигация по 'Planet Bar'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_planet_bar_navigation(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Поочередно нажать на все кнопки 'Planet Bar'.
    5. Проверить: каждая кнопка становится кликабельной после 100% загрузки прогресс-бара.
    6. Проверить: каждая кнопка открывает соответствующую страницу (правильный URL).
    """

    # 🎬 ARRANGE
    aurora.click_uplink()

    # ⚡ ACT
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ✅ ASSERT
    aurora.navigate_to_galaxy_map()
    aurora.navigate_to_flight_cal()
    aurora.navigate_to_cis_index_table()
    aurora.navigate_to_mission_control()
    aurora.navigate_to_settings()


@allure.id("CAS-07")
@allure.title("↩️ Восстановление состояния дашборда после возврата с другой страницы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_dashboard_state_restore_after_browser_back(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на 'Galaxy Map Btn', дождаться перехода на 'galaxy-map.html'.
    5. Нажать на кнопку 'Дашборд', чтобы вернуться назад.
    6. Проверить: все элементы, 2 верхние панели + 6 кнопок, в состоянии 'panel-online'.
    7. Проверить: текст телеметрии содержит зелёную фразу '> CASSANDRA: AURORA, SYSTEM READY...'.
    8. Проверить: кнопка 'Uplink' остаётся неактивной, полупрозрачной, без пульсации.
    9. Проверить: 'sessionStorage' содержит валидные данные пользователя.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.galaxy_map_btn.click()
    aurora.wait_for_url(data.GALAXY_MAP_URL)
    aurora.click_browser_back()
    aurora.wait_for_url(data.DASHBOARD_URL)

    # ✅ ASSERT
    aurora.verify_uplink_button_disabled()
    aurora.verify_uplink_buttons_activated()
    aurora.verify_telemetry_color_with_cassandra(green=True)
    aurora.verify_text(
        aurora.system_telemetry,
        data.GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK,
    )
    aurora.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA,
        check_session=True,
    )


@allure.id("CAS-08")
@allure.title("⚙️ Открытие модалки настроек через кнопку Settings Btn")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_open_settings_modal_via_settings_btn(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Settings Btn'.
    5. Проверить: отображается заголовок "Module Under Construction".
    6. Проверить: отображается кнопка "Крестик закрытия" .
    7. Проверить: Отображается кнопка "Back to Dashboard".
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.click_settings()

    # ✅ ASSERT
    aurora.verify_text(
        aurora.settings_error_title,
        data.TITLE_SETTINGS_ERROR,
    )
    aurora.verify_element_visibility(
        {
            aurora.settings_close_btn: "visible",
            aurora.settings_back_btn: "visible",
        }
    )


@allure.id("CAS-09")
@allure.title("❌ Закрытие модалки настроек кнопкой ✕")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_closing_the_settings_modal_via_the_x_button(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Settings Btn'.
    5. Нажать на кнопку 'settings_close_btn'
    6. Проверить: заголовок модального окна не отображается.
    7. Проверить: url страницы "Дашборд" не изменился.
    8. Проверить: "Galaxy Map" видна.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.click_settings()
    aurora.settings_close_btn.click()

    # ✅ ASSERT
    aurora.wait_for_url(data.DASHBOARD_URL)
    aurora.verify_element_visibility(
        {
            aurora.settings_title: "hidden",
            aurora.galaxy_map_btn: "visible",
        }
    )


@allure.id("CAS-10")
@allure.title("🔙 Закрытие модалки кнопкой 'Back to Dashboard'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.interactions
def test_сlosing_the_settings_modal_via_the_back_button(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Settings Btn'.
    5. Нажать на кнопку 'Back to Dashboard'
    6. Проверить: заголовок модального окна не отображается.
    7. Проверить: url страницы "Дашборд" не изменился.
    8. Проверить: "Galaxy Map" видна.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.click_settings()
    aurora.settings_back_btn.click()

    # ✅ ASSERT
    aurora.wait_for_url(data.DASHBOARD_URL)
    aurora.verify_element_visibility(
        {
            aurora.settings_title: "hidden",
            aurora.galaxy_map_btn: "visible",
        }
    )
