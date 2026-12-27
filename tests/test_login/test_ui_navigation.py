import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("📡 Состояние страницы при загрузке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("component", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_initial_page_state(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Оценить начальное состояние страницы 'Login Page' при загрузке.
    3. Проверить: наличие подзаголовка 'Access to Colonization Assessment System'.
    4. Проверить: поле 'Callsign' пустое и редактируемое.
    5. Проверить: поле 'Access Code' пустое и редактируемое.
    6. Проверить: кнопка 'Establish Connection' неактивна (disabled).
    7. Проверить: текст '> SYSTEM READY. AWAITING CONNECTION', синего цвета.
    """

    # ✅ ASSERT
    login.verify_telemetry_color_not_cassandra(blue=True)
    login.verify_element_state(login.establish_connect_btn, "disabled")
    login.verify_empty_field_state(
        {
            login.callsign_input: False,
            login.access_code_input: False,
        }
    )
    login.verify_text(
        {
            login.page_subtitle: data.COLONIZATION_ACCESS,
            login.system_telemetry: data.BLUE_TELEMETRY_AWAITING_CONNECTION,
        }
    )


@allure.id("CAS-02")
@allure.title("⚡ Реактивное состояние кнопки 'Establish Connection'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_reactive_button_state(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Ввести <4 символов в поле 'Callsign'.
    3. Ввести <4 символов в поле 'Access Code'.
    4. Проверить: кнопка 'Establish Connection' остаётся неактивной `disabled`.
    5. Очистить все поля.
    6. Ввести 4 символа в поле 'Callsign'.
    7. Ввести 4 символа в поле 'Access Code'.
    8. Проверить: кнопка 'Establish Connection' активна.
    """

    # 🎬 ARRANGE
    login.enter_callsign(data.CALLSIGN_TOO_SHORT)
    login.enter_access_code(data.ACCESS_CODE_TOO_SHORT)

    # ✅ ASSERT
    login.verify_element_state(login.establish_connect_btn, "disabled")

    # ⚡ ACT
    login.enter_callsign(data.CALLSIGN_MIN_VALID_4_CHARS, clear=True)
    login.enter_access_code(data.MIN_VALID_LENGTH_STR, clear=True)

    # ✅ ASSERT
    login.verify_element_state(login.establish_connect_btn, "enabled")


@allure.id("CAS-03")
@allure.title("👁️ Переключение видимости ключа доступа")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_toggle_access_code_visibility(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Ввести валидный ключ доступа 'COMET_42' в поле 'Access Code'.
    3. Нажать на кнопку 'Toggle Password' (иконка глаза).
    4. Проверить: при первом клике символы в поле становятся видимыми, иконка глаза меняется.
    5. Нажать на кнопку 'Toggle Password' (иконка глаза).
    6. Проверить: при повторном клике символы скрываются звездочками, иконка глаза возвращается к исходному состоянию.
    """

    # 🎬 ARRANGE
    login.enter_callsign(data.CALLSIGN_AURORA)

    # ⚡ ACT
    login.click_toggle_password()

    # ✅ ASSERT
    login.verify_attribute(login.access_code_input, "type", "text")

    # ⚡ ACT
    login.click_toggle_password()

    # ✅ ASSERT
    login.verify_attribute(login.access_code_input, "type", "password")


@allure.id("CAS-04")
@allure.title("📡 Успешная навигация на страницу `Sign Up`")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_successful_navigation_to_signup(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Нажать на угловую кнопку 'Sign Up'.
    3. Проверить: происходит навигация, 'URL' страницы становится 'signup.html'.
    """

    # ⚡ ACT
    login.click_sign_up()

    # ✅ ASSERT
    login.wait_for_url(data.SIGNUP_URL)


@allure.id("CAS-05")
@allure.title("🔑 Успешная навигация на страницу `Access Restoration`")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_successful_navigation_to_the_access_restoration(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Нажать на угловую кнопку 'Restore'.
    3. Проверить: происходит навигация, 'URL' страницы становится 'access-restoration.html'.
    """

    # ⚡ ACT
    login.click_restore()

    # ✅ ASSERT
    login.wait_for_url(data.ACCESS_RESTORATION_URL)


@allure.id("CAS-06")
@allure.title("📡 Валидация hover-эффекта кнопки Sign Up")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.ui_navigation
def test_sign_up_button_hover_effect_validation(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. С помощью ActionChains навести курсор на data-wm-id='Sign up-btn'.
    3. Проверить: CSS-свойство transform содержит scale(1.15).
    """

    # ✅ ASSERT
    login.verify_hover_effects(login.sign_up_btn, "Sign Up", expected_scale=1.15)
