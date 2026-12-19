import allure
import pytest

from pages.galaxy_map import GalaxyMapPage
from tests import data


@allure.id("CAS-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "galaxy-map")
@pytest.mark.regress
@pytest.mark.galaxy_map
@pytest.mark.errors_ui
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу 'Galaxy map Page'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'login.html'.
    """

    # ⚡ ACT
    galaxy_map_page = GalaxyMapPage()
    galaxy_map_page.open_unauthenticated(data.GALAXY_MAP_URL)

    # ✅ ASSERT
    galaxy_map_page.verify_text(
        galaxy_map_page.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED
    )
    galaxy_map_page.verify_telemetry_color_with_cassandra(red=True)
    galaxy_map_page.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "galaxy-map")
@pytest.mark.regress
@pytest.mark.galaxy_map
@pytest.mark.errors_ui
def test_redirect_corrupted_session_mission_control(login_page):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Galaxy map page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 2.0 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login_page.set_corrupted_user_data(check_session=True)

    galaxy_map_page = GalaxyMapPage()
    galaxy_map_page.open()

    # ✅ ASSERT
    galaxy_map_page.verify_text(
        galaxy_map_page.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED
    )
    galaxy_map_page.verify_telemetry_color_with_cassandra(red=True)
    galaxy_map_page.wait_for_url(data.LOGIN_URL)
    galaxy_map_page.verify_user_data_in_storage(check_session=True, should_exist=False)
