import allure
import pytest

from tests import data


@allure.id("DASH-FUN-01")
@allure.title("💡 Динамическая подстановка данных в тултипы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.functional
def test_tooltips_display_dynamic_data(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Навести курсор мыши на "Role Panel" и "User Panel".
    3. Проверить: тултип "Role Panel" отображает актуальные данные "Access: Level".
    4. Проверить: тултип "User Panel" отображает актуальные данные "ID:".
    """

    # ⚡ ACT
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ✅ ASSERT
    aurora.verify_tooltips_dynamic_data(data.USER_AURORA)


@allure.id("DASH-FUN-02")
@allure.title("🌌 Пост-активационная навигация по 'Planet Bar'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.functional
def test_planet_bar_navigation(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Поочередно нажать на все кнопки "Planet Bar".
    3. Проверить: каждая кнопка открывает соответствующую страницу, правильный URL.
    """

    # ⚡ ACT
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ✅ ASSERT
    aurora.navigate_to_galaxy_map()
    aurora.navigate_to_flight_cal()
    aurora.navigate_to_cis_index_table()
    aurora.navigate_to_mission_control()
    aurora.navigate_to_settings()


@allure.id("DASH-FUN-03")
@allure.title("⚙️ Открытие модалки настроек через кнопку Settings Btn")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.functional
def test_open_settings_modal_via_settings_btn(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку "Cassandra Settings".
    3. Проверить: отображается модальное окно с корректным заголовком.
    4. Проверить: отображается кнопка закрытия "Крестик".
    5. Проверить: отображается кнопка "Back to Dashboard".
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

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


@allure.id("DASH-FUN-04")
@allure.title("❌ Закрытие модалки настроек кнопкой ✕")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.functional
def test_closing_the_settings_modal_via_the_x_button(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку "Cassandra Settings".
    3. Нажать на кнопку закрытия модального окна "Крестик".
    4. Проверить: модальное окно закрылось.
    5. Проверить: URL страницы остался "Dashboard.html".
    6. Проверить: кнопка "Galaxy Map" видна.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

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


@allure.id("DASH-FUN-05")
@allure.title("🔙 Закрытие модалки кнопкой 'Back to Dashboard'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.functional
def test_сlosing_the_settings_modal_via_the_back_button(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку "Cassandra Settings".
    3. Нажать на кнопку закрытия модального окна "Back to Dashboard".
    4. Проверить: модальное окно закрылось.
    5. Проверить: URL страницы остался "Dashboard.html".
    6. Проверить: кнопка "Galaxy Map" видна.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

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
