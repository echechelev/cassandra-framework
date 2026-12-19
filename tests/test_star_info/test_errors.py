import allure
import pytest

from pages.star_info import StarInfoPage
from tests import data


@allure.id("CAS-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "star-info")
@pytest.mark.regress
@pytest.mark.star_info
@pytest.mark.errors_ui
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу 'star-info.html?star=sun'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'login.html'.
    """

    # ⚡ ACT
    star_info = StarInfoPage()
    star_info.open_unauthenticated(data.STAR_INFO_URL["sun"])

    # ✅ ASSERT
    star_info.verify_text(star_info.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    star_info.verify_telemetry_color_with_cassandra(red=True)
    star_info.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "star-info")
@pytest.mark.regress
@pytest.mark.star_info
@pytest.mark.errors_ui
def test_redirect_corrupted_session_mission_control(login_page):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Star info page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 2.0 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login_page.set_corrupted_user_data(check_session=True)

    star_info = StarInfoPage()
    star_info.open(data.STAR_INFO_URL["sagittarius-a"])

    # ✅ ASSERT
    star_info.verify_text(star_info.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    star_info.verify_telemetry_color_with_cassandra(red=True)
    star_info.wait_for_url(data.LOGIN_URL)
    star_info.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CAS-03")
@allure.title("🌌 Обработка отсутствующего параметра звезды")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "star-info")
@pytest.mark.regress
@pytest.mark.star_info
@pytest.mark.errors_ui
def test_redirect_on_missing_star_parameter(star_info_page):
    """
    Сценарий:
    1. Перейти на страницу star-info.html без параметра ?star=.
    2. Проверить: URL после загрузки страницы.
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'galaxy-map.html'.
    """
    # ⚡ ACT
    star_info: StarInfoPage = star_info_page(
        data.STAR_INFO_URL["no-star"], expect_redirect=True
    )

    # ✅ ASSERT
    star_info.wait_for_url(data.GALAXY_MAP_URL)
