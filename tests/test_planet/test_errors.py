import allure
import pytest

from pages.planet import PlanetPage
from tests import data


@allure.id("CAS-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "planet")
@pytest.mark.regress
@pytest.mark.planet
@pytest.mark.errors_ui
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу planet.html?star=sun&planet=earth.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'login.html'.
    """

    # ⚡ ACT
    planet = PlanetPage()
    planet.open_unauthenticated(data.PLANET_URL_SUN["earth"])

    # ✅ ASSERT
    planet.verify_text(planet.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    planet.verify_telemetry_color_with_cassandra(red=True)
    planet.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "planet")
@pytest.mark.regress
@pytest.mark.planet
@pytest.mark.errors_ui
def test_redirect_corrupted_session_mission_control(login_page):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Planet Page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 2.0 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login_page.set_corrupted_user_data(check_session=True)

    planet = PlanetPage()
    planet.open(data.PLANET_URL_SUN["mercury"], expect_redirect=True)

    # ✅ ASSERT
    planet.verify_text(planet.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    planet.verify_telemetry_color_with_cassandra(red=True)
    planet.wait_for_url(data.LOGIN_URL)
    planet.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CAS-03")
@allure.title("🚫 Обработка отсутствующего параметра планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "planet")
@pytest.mark.regress
@pytest.mark.planet
@pytest.mark.errors_ui
def test_redirect_on_missing_planet_parameter(planet_page):
    """
    Сценарий:
    1. Перейти на страницу planet.html?star=sun (без &planet=).
    2. Проверить: URL после загрузки страницы.
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'galaxy-map.html'.
    """
    # ⚡ ACT
    planet: PlanetPage = planet_page(
        data.PLANET_URL_INVALID["no-planet"], expect_redirect=True
    )

    # ✅ ASSERT
    planet.wait_for_url(data.GALAXY_MAP_URL)
