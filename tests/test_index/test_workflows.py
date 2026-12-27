import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🔄 Полный цикл навигации по всем точкам входа с возвратом на Index")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "index")
@pytest.mark.regress
@pytest.mark.index
@pytest.mark.workflows
def test_full_navigation_cycle_with_return_to_index(index):
    """
    Сценарий:
    1. Открыть страницу 'Index Page' (index.html).
    2. Кликнуть на кнопку 'Log In', дождаться перехода на 'login.html'.
    3. Нажать кнопку 'Назад' в браузере, вернуться на 'index.html'.
    4. Кликнуть на кнопку 'Sign Up', дождаться перехода на 'signup.html'.
    5. Нажать кнопку 'Назад' в браузере, вернуться на 'index.html'.
    6. Кликнуть на кнопку 'Restore', дождаться перехода на 'access-restoration.html'.
    7. Нажать кнопку 'Назад' в браузере, вернуться на 'index.html'.
    8. Проверить: все элементы Index (логотип, заголовок, слоган, кнопки, футер) присутствуют и корректно отображаются.
    """

    # ⚡ ACT
    index.click_log_in()
    index.wait_for_url(data.LOGIN_URL)
    index.click_browser_back()
    index.wait_for_url(data.INDEX_URL)

    index.click_sign_up()
    index.wait_for_url(data.SIGNUP_URL)
    index.click_browser_back()
    index.wait_for_url(data.INDEX_URL)

    index.click_restore()
    index.wait_for_url(data.ACCESS_RESTORATION_URL)
    index.click_browser_back()
    index.wait_for_url(data.INDEX_URL)

    # ✅ ASSERT
    index.verify_ecg_animation_in_dom()
    index.verify_text(index.logo_cassan, data.LOGO_CASSAN)
    index.verify_text(index.logo_dra, data.LOGO_DRA)
    index.verify_text(index.project_title, data.PROJECT_TITLE)
    index.verify_text(index.project_slogan, data.PROJECT_SLOGAN)
    index.verify_text(index.footer_copyright, data.COPYRIGHT_TEXT)

    index.check_button_content(
        {
            "nav-login-btn": "LOG IN",
            "nav-signup-btn": "SIGN UP",
            "nav-restore-btn": "RESTORE",
        }
    )
