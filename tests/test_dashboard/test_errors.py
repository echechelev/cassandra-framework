import allure
import pytest

from pages.dashboard import DashboardPage
from tests import data


@allure.id("CAS-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.errors_ui
def test_access_denied_redirect_on_empty_storage(dashboard):
    """
    Сценарий:
    1. Перейти на страницу 'Dashboard Page'.
    2. Проверить: текст телеметрии становится красным и содержит '> ACCESS DENIED. REDIRECTING...'
    3. Проверить: через 1.5 сек происходит автоматический редирект на 'login.html'.
    """
    # ✅ ASSERT
    dashboard.verify_text(
        dashboard.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED
    )
    dashboard.verify_telemetry_color_with_cassandra(red=True)
    dashboard.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.errors_ui
def test_redirect_corrupted_session(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу 'Dashboard Page'.
    4. Проверить: телеметрия отображает красным цветом '> DATA CORRUPTED. REDIRECTING...'.
    5. Проверить: через 1.5 сек происходит редирект на login.html.
    6. Проверить: ключ 'currentUser' удалён из 'sessionStorage'.
    """

    # ⚡ ACT
    login.set_corrupted_user_data(check_session=True)

    dashboard = DashboardPage()
    dashboard.open()

    # ✅ ASSERT
    dashboard.verify_text(
        dashboard.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED
    )
    dashboard.verify_telemetry_color_with_cassandra(red=True)
    dashboard.wait_for_url(data.LOGIN_URL)
    dashboard.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CAS-03")
@allure.title("🔙 Защита от восстановления сессии через кнопку 'Назад' после 'Logout'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.errors_ui
def test_logout_protection_via_browser_back(aurora):
    """
    Сценарий:
    1. Проверить: ключ 'currentUser' в 'sessionStorage' отсутствует (null).
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Logout Button' и дождаться редиректа на 'login.html' .
    5. Нажать кнопку 'Назад' в браузере.
    6. Проверить: пользователь остаётся на 'login.html'.
    7. Проверить: ключ 'currentUser' в 'sessionStorage' отсутствует.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.logout_btn.click()
    aurora.wait_for_url(data.LOGIN_URL)
    aurora.click_browser_back()

    # ✅ ASSERT
    aurora.wait_for_url(data.LOGIN_URL)
    aurora.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA, check_session=True, should_exist=False
    )


@allure.id("CAS-04")
@allure.title("🛡️ Защита от спама кликов по кнопке `Uplink`")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.errors_ui
def test_uplink_spam_click_protection(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Выполнить 3 последовательных клика по кнопке 'Uplink'.
    4. Проверить: проходит только 1 клик, кнопка становится неактивной.
    5. Проверить: контейнер прогресс-бара появился только один раз.
    """
    # ⚡ ACT
    aurora.spam_click_diagnostics()

    # ✅ ASSERT
    aurora.verify_progress_bar_appeared_once()
    aurora.verify_uplink_button_disabled()
