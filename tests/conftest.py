import os
from collections.abc import Callable, Iterator

import pytest
from selene import be, browser
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.access_restoration import AccessRestorationPage
from pages.cis_index_table import CisIndexTablePage
from pages.dashboard import DashboardPage
from pages.flight_calc import FlightCalcPage
from pages.galaxy_map import GalaxyMapPage
from pages.index import IndexPage
from pages.login import LoginPage
from pages.mission_control import MissionControlPage
from pages.planet import PlanetPage
from pages.signup import SignupPage
from pages.star_info import StarInfoPage
from pages.star_system import StarSystemPage
from tests import data

# ========================================================================
# region 1️⃣ ⚙️ КОНФИГУРАЦИЯ И БРАУЗЕР
# ========================================================================
# 🌍 УНИВЕРСАЛЬНАЯ КОНФИГУРАЦИЯ ОКРУЖЕНИЯ
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "app"))
SAFE_DIR = APP_DIR.replace("\\", "/")
BASE_URL = os.getenv("CASSANDRA_URL", f"file:///{SAFE_DIR}/")
SHOW_BROWSER = os.getenv("SHOW_BROWSER", "False").lower() == "true"


@pytest.fixture(scope="function", autouse=True)
def setup_browser():
    """🚀 Запускает браузер перед тестом и закрывает после (полная изоляция)."""
    chrome_options = Options()

    if not SHOW_BROWSER:
        chrome_options.add_argument("--headless=new")

    # Стабильность в headless и CI
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Убираем лишние уведомления и автоматизацию
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    # Инициализация драйвера
    browser.config.driver = webdriver.Chrome(options=chrome_options)
    browser.config.base_url = BASE_URL
    browser.config.window_width = 1920
    browser.config.window_height = 1080

    browser.config.timeout = 6

    yield

    browser.quit()


# ========================================================================
# region 2️⃣ 🌐 НАВИГАЦИЯ
# ========================================================================
@pytest.fixture()
def login() -> Iterator[LoginPage]:
    """🔓 Открывает страницу логина и очищает Storage после теста."""
    page = LoginPage()
    page.open()

    yield page

    page.clear_all_storages()


@pytest.fixture()
def signup() -> Iterator[SignupPage]:
    """🔓 Открывает страницу регистрации и очищает Storage после теста."""
    page = SignupPage()
    page.open()

    yield page

    page.clear_all_storages()


@pytest.fixture()
def restore() -> Iterator[AccessRestorationPage]:
    """🔓 Открывает страницу восстановления и очищает Storage после теста."""
    page = AccessRestorationPage()
    page.open()

    yield page

    page.clear_all_storages()


@pytest.fixture()
def index() -> Iterator[IndexPage]:
    """🔓 Открывает страницу индекса и очищает Storage после теста."""
    page = IndexPage()
    page.open()

    yield page

    page.clear_all_storages()


@pytest.fixture()
def dashboard() -> Iterator[DashboardPage]:
    """🔓 Открывает страницу дашборда и очищает Storage после теста."""
    page = DashboardPage()
    page.open()

    yield page

    page.clear_all_storages()


@pytest.fixture
def galaxy(aurora: DashboardPage) -> Iterator[GalaxyMapPage]:
    """🔓 Открывает страницу карты галактик без ожидания аплинка и очищает Storage после теста."""

    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    aurora.galaxy_map_btn.should(be.visible)

    aurora.click_galaxy_map()
    aurora.wait_for_url(data.GALAXY_MAP_URL)

    page = GalaxyMapPage()
    yield page

    page.clear_all_storages()


@pytest.fixture
def flight(aurora: DashboardPage) -> Iterator[FlightCalcPage]:
    """🔓 Открывает страницу калькулятора полетов без ожидания аплинка и очищает Storage после теста."""

    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    page = FlightCalcPage()
    page.open()
    yield page

    page.clear_all_storages()


@pytest.fixture()
def cis(aurora: DashboardPage) -> Iterator[CisIndexTablePage]:
    """🔓 Открывает страницу cis без ожидания аплинка и очищает Storage после теста."""
    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    page = CisIndexTablePage()
    page.open()
    yield page

    page.clear_all_storages()


@pytest.fixture
def mission(aurora: DashboardPage) -> Iterator[MissionControlPage]:
    """🔓 Открывает страницу контроля миссий без ожидания аплинка и очищает Storage после теста."""

    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    page = MissionControlPage()
    page.open()
    yield page

    page.clear_all_storages()


@pytest.fixture
def open_star_system(galaxy: GalaxyMapPage) -> Callable[[str], StarSystemPage]:
    """
    Фабрика страниц.
    Принимает ключ звезды, кликает по ней на карте и возвращает готовый StarSystemPage.
    """
    def _factory(star_key: str) -> StarSystemPage:
        galaxy.click_star_button(star_key)
        return StarSystemPage()

    return _factory


@pytest.fixture
def open_star_info(aurora: DashboardPage) -> Callable[[str, bool], StarInfoPage]:
    """
    Фабрика страниц Star Info.
    1. Логинится под Авророй.
    2. Пропускает аплинк и обновляет страницу.
    3. Открывает Star Info по переданному URL из data.

    Args:
        url_path: Путь к странице (например, data.STAR_INFO_URL['sun']).
        expect_redirect: Если True, метод open не будет ждать отрисовки
                         tech-panel (используется для тестов редиректа).
    """
    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    def _factory(url_path: str, expect_redirect: bool = False) -> StarInfoPage:
        return StarInfoPage().open(url_path, expect_redirect=expect_redirect)

    return _factory


@pytest.fixture
def open_planet(aurora: DashboardPage) -> Callable[[str, bool], PlanetPage]:
    """
    Фабрика страниц Planet.
    1. Логинится под Авророй.
    2. Пропускает аплинк и обновляет страницу.
    3. Открывает Planet Page по переданному URL из data.

    Args:
        url_path: Путь к странице (например, data.PLANET_URL['earth']).
        expect_redirect: Если True, метод open не будет ждать отрисовки
                         tech-panel (используется для тестов редиректа).
    """
    aurora.fast_forward_uplink()
    aurora.click_refresh_page()

    def _factory(url_path: str, expect_redirect: bool = False) -> PlanetPage:
        return PlanetPage().open(url_path, expect_redirect=expect_redirect)

    return _factory


# ========================================================================
# region 3️⃣ 👤 АВТОРИЗАЦИЯ
# ========================================================================
@pytest.fixture()
def aurora() -> Iterator[DashboardPage]:
    """Логин под AURORA → переход на Dashboard → очистка после теста."""

    page = _do_login(data.NAME_AURORA, data.ACCESS_CODE_AURORA)

    yield page

    page.clear_all_storages()


@pytest.fixture()
def orion() -> Iterator[DashboardPage]:
    """Логин под ORION → переход на Dashboard → очистка после теста."""

    page = _do_login(data.NAME_ORION, data.ACCESS_CODE_ORION)

    yield page

    page.clear_all_storages()


@pytest.fixture()
def nova(nova_created: SignupPage) -> Iterator[DashboardPage]:
    """Создание NOVA → логин переход → на Dashboard → очистка после теста."""

    page = _do_login(data.NAME_NOVA, data.ACCESS_CODE_NOVA)

    yield page

    page.clear_all_storages()


@pytest.fixture()
def knopa(knopa_restored: AccessRestorationPage) -> Iterator[DashboardPage]:
    """Восстановление KNOPA → логин → переход на Dashboard → очистка после теста."""

    page = _do_login(data.NAME_KNOPA, data.ACCESS_CODE_KNOPA)

    yield page

    page.clear_all_storages()


# ========================================================================
# region 4️⃣ 🛠️ СОЗДАНИЕ/ВОССТАНОВЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ
# ========================================================================
@pytest.fixture
def nova_created() -> Iterator[SignupPage]:
    """Создает пользователя NOVA через UI регистрации."""
    page = SignupPage()
    page.open()

    page.enter_full_name(data.NAME_NOVA)
    page.select_role(data.ROLE_ENGINEER)
    page.click_proceed()

    page.enter_access_code(data.ACCESS_CODE_NOVA)
    page.enter_confirm_access_code(data.ACCESS_CODE_NOVA)
    page.enter_recovery_cipher(data.RECOVERY_CIPHER_NOVA)
    page.click_complete_registration()

    yield page


@pytest.fixture
def knopa_restored() -> Iterator[AccessRestorationPage]:
    """Восстанавливает доступ пользователю KNOPA через UI."""
    page = AccessRestorationPage()
    page.open()

    page.enter_callsign(data.CALLSIGN_KNOPA)
    page.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    page.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    page.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)
    page.click_restore_access()

    yield page


# ========================================================================
# region 5️⃣ ⚙️ Хелпер-функции
# ========================================================================
def _do_login(callsign: str, access_code: str) -> DashboardPage:
    """Выполняет процедуру логина и возвращает объект DashboardPage."""
    login_page = LoginPage()
    login_page.open()
    login_page.enter_callsign(callsign)
    login_page.enter_access_code(access_code)
    login_page.click_establish_connect()

    dashboard_page = DashboardPage()
    dashboard_page.wait_for_url(data.DASHBOARD_URL)

    return dashboard_page


def pytest_sessionstart(session):
    """Создает файл environment.properties для красивого отображения в Allure Report."""
    os.makedirs("allure-results", exist_ok=True)
    with open("allure-results/environment.properties", "w", encoding="utf-8") as f:
        f.write(f"Base URL={BASE_URL}\n")
        f.write(f"Headless Mode={not SHOW_BROWSER}\n")
        f.write("Browser=Google Chrome\n")
        f.write("Framework=Selene + Pytest\n")
