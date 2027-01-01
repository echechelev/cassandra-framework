import allure
import pytest

from pages.dashboard import DashboardPage
from tests import data


@allure.id("DASH-ERR-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Очистить sessionStorage (удалить currentUser).
    3. Перейти на страницу "Dashboard.html" и перезагрузить её.
    4. Проверить: текст и цвет телеметрии (ошибка доступа).
    5. Проверить: происходит автоматический редирект на "login.html".
    """

    # ⚡ ACT
    dashboard = DashboardPage()
    dashboard.open_unauthenticated(data.DASHBOARD_URL)

    # ✅ ASSERT
    dashboard.verify_telemetry_message_color(red=True)
    dashboard.verify_text(dashboard.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    dashboard.wait_for_url(data.LOGIN_URL)


@allure.id("DASH-ERR-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_redirect_corrupted_session(login):
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу "Dashboard.html".
    4. Проверить: текст и цвет телеметрии.
    5. Проверить: происходит редирект на "login.html".
    6. Проверить: ключ 'currentUser' удалён из sessionStorage после редиректа.
    """

    # ⚡ ACT
    login.set_corrupted_user_data(check_session=True)

    dashboard = DashboardPage()
    dashboard.open()

    # ✅ ASSERT
    dashboard.verify_telemetry_message_color(red=True)
    dashboard.verify_text(dashboard.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    dashboard.wait_for_url(data.LOGIN_URL)
    dashboard.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("DASH-ERR-03")
@allure.title("🛡️ Защита от спама кликов по кнопке `Uplink`")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_uplink_spam_click_protection(aurora):
    """
    Сценарий:
    1. Выполнить 3 последовательных клика по кнопке 'Uplink'.
    2. Проверить: проходит только 1 клик, кнопка становится неактивной.
    3. Проверить: контейнер прогресс-бара появился только один раз.
    """
    # ⚡ ACT
    aurora.spam_click_diagnostics()

    # ✅ ASSERT
    aurora.verify_progress_bar_appeared_once()
    aurora.verify_uplink_button_disabled()


@allure.id("DASH-ERR-04")
@allure.title("🔒 Проверка неактивности кнопки 'Logout' до полной активации")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_logout_button_inactive_before_activation(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink".
    2. Дождаться появления кнопки "Logout" во время загрузки прогресс-бара.
    3. Проверить: кнопка "Logout" остается неактивной до завершения загрузки.
    4. Проверить: попытка клика по кнопке не приводит к переходу на страницу входа.
    """

    # ⚡ ACT
    aurora.click_uplink()

    # ✅ ASSERT
    aurora.verify_logout_button_inactive()
    aurora.wait_for_url(data.DASHBOARD_URL)


@allure.id("DASH-ERR-05")
@allure.title("🔒 Проверка неактивности кнопок 'Planet Bar' до полной активации")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_planet_bar_buttons_inactive_before_activation(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink".
    2. Кликнуть на каждую поочередно появляющуюся кнопку "Planet Bar" во время загрузки.
    3. Проверить: каждая кнопка остается неактивной, а клик по ней не меняет URL.
    4. Контрольная проверка: после всех попыток клика страница остается на Dashboard.
    """

    # ⚡ ACT
    aurora.click_uplink()

    # ✅ ASSERT
    aurora.verify_planet_bar_buttons_inactive()
    aurora.wait_for_url(data.DASHBOARD_URL)


@allure.id("DASH-ERR-06")
@allure.title("🔒 Проверка неактивности инфо-панелей до полной активации")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.errors
def test_info_panels_inactive_before_activation(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink".
    2. Проверить: до полной активации инфо-панели скрыты.
    3. Проверить: до полной активации инфо-панели некликабельны.
    """

    # ⚡ ACT
    aurora.click_uplink()

    # ✅ ASSERT
    aurora.verify_panels_are_offline()


