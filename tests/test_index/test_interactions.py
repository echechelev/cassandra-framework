import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🧭 Успешная навигация на страницу 'Login'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.interactions
def test_successful_navigation_to_login_page(index):
    """
    Сценарий:
    1. Перейти на страницу 'Index page'.
    2. Нажать на кнопку 'Log in'.
    3. Проверить: происходит навигация на страницу логина, url 'login.html'.
    """

    # ⚡ ACT
    index.click_log_in()

    # ✅ ASSERT
    index.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-02")
@allure.title("🧭 Успешная навигация на страницу 'Signup'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.interactions
def test_successful_navigation_to_signup_page(index):
    """
    Сценарий:
    1. Перейти на страницу 'Index page'.
    2. Нажать на кнопку 'Sign up'.
    3. Проверить: происходит навигация на страницу регистрации, url 'signup.html'.
    """

    # ⚡ ACT
    index.click_sign_up()

    # ✅ ASSERT
    index.wait_for_url(data.SIGNUP_URL)


@allure.id("CAS-03")
@allure.title("🧭 Успешная навигация на страницу 'Access Restoration'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.interactions
def test_successful_navigation_to_access_restoration_page(index):
    """
    Сценарий:
    1. Перейти на страницу 'Index page'.
    2. Нажать на кнопку 'Restore'.
    3. Проверить: происходит навигация на страницу восстановления, url 'access-restoration.html'.
    """

    # ⚡ ACT
    index.click_restore()

    # ✅ ASSERT
    index.wait_for_url(data.ACCESS_RESTORATION_URL)


@allure.id("CAS-04")
@allure.title("🖱️ Валидация 'hover'-эффекта кнопки")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.interactions
def test_validate_button_hover_effect(index):
    """
    Сценарий:
    1. Перейти на страницу 'Index page'.
    2. Навести курсор на кнопку 'Log in'.
    3. Проверить: CSS-свойство 'transform' меняется на 'scale(1.15)'.
    """

    # ✅ ASSERT
    index.verify_hover_effects(index.log_in_btn, "Log in", expected_scale=1.15)


@allure.id("CAS-05")
@allure.title("💓 Проверка наличия и параметров анимации ЭКГ в DOM")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.interactions
def test_validate_ecg_animation_in_dom(index):
    """
    Сценарий:
    1. Перейти на страницу 'Index page'.
    2. Найти элементы с классом '.heartbeat-path'.
    3. Проверить: элементов 2 штуки (.heartbeat-blue и .heartbeat-white).
    4. Проверить: CSS-свойство 'animation-name' равно 'drawHeartbeat'.
    5. Проверить: CSS-свойство 'animation-duration' равно '15s'.
    """

    # ✅ ASSERT
    index.verify_ecg_animation_in_dom()
