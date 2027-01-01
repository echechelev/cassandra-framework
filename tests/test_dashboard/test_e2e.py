import allure
import pytest

from tests import data


@allure.id("DASH-E2E-01")
@allure.title("🚀 Полная последовательность активации 'Uplink'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_full_uplink_activation_sequence(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и дождаться полного заполнения прогресс-бара.
    2. Проверить: кнопка "Uplink" становится неактивной, а кнопка "Logout" — активной.
    3. Проверить: кнопки "Planet Bar", "Role Panel" и "User Panel" становятся активными.
    4. Проверить: в "Role Panel" отображается корректная роль пользователя.
    5. Проверить: в "User Panel" отображается корректный позывной пользователя.
    6. Проверить: текст и цвет телеметрии.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()

    # ⚡ ACT
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ✅ ASSERT
    aurora.verify_uplink_button_disabled()
    aurora.verify_dashboard_element_state(
        {
            aurora.logout_btn: "enabled",
            aurora.role_panel: "enabled",
            aurora.user_panel: "enabled",
            aurora.galaxy_map_btn: "enabled",
            aurora.flight_calc_btn: "enabled",
            aurora.cis_index_table_btn: "enabled",
            aurora.mission_control_btn: "enabled",
            aurora.cassandra_settings_btn: "enabled",
        }
    )

    aurora.verify_text(
        {
            aurora.role_panel: data.ROLE_DISPLAY_SPECIALIST,
            aurora.user_panel: data.NAME_AURORA,
            aurora.system_telemetry: data.GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK,
        }
    )
    aurora.verify_telemetry_message_color(green=True)


@allure.id("DASH-E2E-02")
@allure.title("🌑 Успешный выход из системы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_logout_success(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку 'Logout'.
    3. Проверить: ключ currentUser из 'sessionStorage' удален.
    4. Проверить: открывается страница 'login.html'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ⚡ ACT
    aurora.click_logout()

    # ✅ ASSERT
    aurora.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA, check_session=True, should_exist=False
    )
    aurora.wait_for_url(data.LOGIN_URL)


@allure.id("DASH-E2E-03")
@allure.title("🔄 Сохранение состояния дашборда при возврате через кнопку 'Назад'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_state_preservation_on_browser_back(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку "Galaxy Map".
    3. Нажать кнопку "Назад" в браузере.
    4. Проверить: в sessionStorage присутствуют ключи "currentUser" и "uplinkCompleted".
    5. Проверить: кнопки "Planet Bar" активны.
    6. Проверить: текст и цвет телеметрии.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ⚡ ACT
    aurora.click_galaxy_map()
    aurora.click_browser_back()

    # ✅ ASSERT
    aurora.verify_telemetry_message_color(green=True)
    aurora.verify_text(
        aurora.system_telemetry,
        data.GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK,
    )
    aurora.verify_session_storage_key(
        [
            "currentUser",
            "uplinkCompleted",
        ]
    )
    aurora.verify_dashboard_element_state(
        {
            aurora.galaxy_map_btn: "enabled",
            aurora.flight_calc_btn: "enabled",
            aurora.cis_index_table_btn: "enabled",
            aurora.mission_control_btn: "enabled",
            aurora.cassandra_settings_btn: "enabled",
        }
    )


@allure.id("DASH-E2E-04")
@allure.title("🔙 Защита от восстановления сессии через кнопку 'Назад' после 'Logout'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_logout_protection_via_browser_back(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать кнопку "Logout".
    3. Нажать кнопку "Назад" в браузере.
    4. Проверить: открывается страница "dashboard.html".
    5. Проверить: текст и цвет телеметрии.
    6. Проверить: происходит переадресация на "login.html".
    7. Проверить: ключ "currentUser" в sessionStorage отсутствует.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ⚡ ACT
    aurora.logout_btn.click()
    aurora.click_browser_back()

    # ✅ ASSERT
    aurora.wait_for_url(data.DASHBOARD_URL)
    aurora.verify_telemetry_message_color(red=True)
    aurora.verify_text(aurora.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    aurora.wait_for_url(data.LOGIN_URL)
    aurora.verify_session_storage_key("currentUser", expected_present=False)
