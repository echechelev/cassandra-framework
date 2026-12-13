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
    mission_control.verify_telemetry_text(data.RED_TELEMETRY_ACCESS_DENIED)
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
    mission_control.verify_telemetry_text(
        expected_text=data.RED_TELEMETRY_DATA_CORRUPTED
    )
    mission_control.verify_telemetry_color_with_cassandra(red=True)
    mission_control.wait_for_url(data.LOGIN_URL)
    mission_control.verify_user_data_in_storage(check_session=True, should_exist=False)