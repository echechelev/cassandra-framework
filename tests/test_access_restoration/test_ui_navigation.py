import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("📋 Состояние страницы при загрузке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_initial_page_state(restore_page):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Проверить: виден подзаголовок 'Access Restoration Protocol'.
    3. Проверить: поля 'Callsign', 'Recovery Cipher', 'New Access Code', 'Confirm Access Code' пустые.
    4. Проверить: кнопка 'RESTORE ACCESS' неактивна (disabled).
    5. Проверить: телеметрия синего цвета с текстом '> SYSTEM READY. AWAITING RESTORATION PROTOCOL'.
    """

    # ✅ ASSERT
    restore_page.verify_telemetry_color_not_cassandra(blue=True)
    restore_page.verify_text(
        {
            restore_page.page_subtitle: data.RESTORATION_PROTOCOL,
            restore_page.system_telemetry: data.BLUE_TELEMETRY_AWAITING_RESTORATION,
        }
    )
    restore_page.verify_empty_field_state(
        {
            restore_page.callsign_input: False,
            restore_page.recovery_cipher_input: False,
            restore_page.new_access_code_input: False,
            restore_page.confirm_access_code_input: False,
        }
    )
    restore_page.verify_element_state(
        restore_page.restore_access_btn, expected_state="disabled"
    )


@allure.id("CAS-02")
@allure.title("⚡ Реактивное состояние кнопки 'RESTORE ACCESS'.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_reactive_button_state(restore_page):
    """
    Сценарий:
    1. Перейти на страницу `Access Restoration`.
    2. Ввести <4 символов в поле 'CALLSIGN'.
    3. Ввести <4 символов в поле 'RECOVERY CIPHER'.
    4. Ввести в поля 'New Access Code' и 'Confirm Access Code' <4 символов.
    5. Проверить: кнопка 'RESTORE ACCESS' остаётся неактивной `disabled`.
    6. Очистить все поля.
    7. Ввести 4 символа в поле 'CALLSIGN'.
    8. Ввести 4 символа в поле 'RECOVERY CIPHER'.
    9. Ввести в поля 'New Access Code' и 'Confirm Access Code' 4+ символов.
    10. Проверить: кнопка 'RESTORE ACCESS' активна `enabled`.
    """

    # 🎬 ARRANGE
    restore_page.enter_callsign(data.CALLSIGN_TOO_SHORT)
    restore_page.enter_recovery_cipher(data.RECOVERY_CIPHER_TOO_SHORT)
    restore_page.enter_new_access_code(data.ACCESS_CODE_TOO_SHORT)
    restore_page.enter_confirm_access_code(data.ACCESS_CODE_TOO_SHORT)

    # ✅ ASSERT
    restore_page.verify_element_state(restore_page.restore_access_btn, "disabled")

    # ⚡ ACT
    restore_page.enter_callsign(data.CALLSIGN_MIN_VALID_4_CHARS, clear=True)
    restore_page.enter_recovery_cipher(data.MIN_VALID_LENGTH_STR, clear=True)
    restore_page.enter_new_access_code(data.MIN_VALID_LENGTH_STR, clear=True)
    restore_page.enter_confirm_access_code(data.MIN_VALID_LENGTH_STR, clear=True)

    # ✅ ASSERT
    restore_page.verify_element_state(restore_page.restore_access_btn, "enabled")


@allure.id("CAS-03")
@allure.title("👁️ Переключение видимости полей пароля")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_toggle_access_code_visibility(restore_page):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Ввести текст 'AERO_99' в поле 'New Access Code'.
    3. Ввести текст 'AERO_99' в поле 'Confirm Access Code'.
    4. Нажать на кнопки 'Toggle Password' (иконка глаза).
    5. Проверить: символы в полях, становятся видимыми (тип меняется на 'text').
    6. Нажать повторно на кнопки 'Toggle Password' (иконка глаза).
    7. Проверить: при повторном клике символы в полях скрываются (тип возвращается к 'password').
    """

    # 🎬 ARRANGE
    restore_page.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore_page.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore_page.click_toggle_new_access_code()
    restore_page.click_toggle_confirm_access_code()

    # ✅ ASSERT
    restore_page.verify_attribute(
        {
            restore_page.new_access_code_input: "text",
            restore_page.confirm_access_code_input: "text",
        },
        attr_name="type",
    )

    # ⚡ ACT
    restore_page.click_toggle_new_access_code()
    restore_page.click_toggle_confirm_access_code()

    # ✅ ASSERT
    restore_page.verify_attribute(
        {
            restore_page.new_access_code_input: "password",
            restore_page.confirm_access_code_input: "password",
        },
        attr_name="type",
    )


@allure.id("CAS-04")
@allure.title("🔭 Успешная навигация на страницу Log In.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_navigation_to_login(restore_page):
    """
    Сценарий:
    1. Перейти на странцу 'Access Restoration'.
    2. Нажать на кнопку 'Log in'.
    3. Проверить: происходит навигация, url страницы становится 'login.html'.
    """

    # ⚡ ACT
    restore_page.click_log_in()

    # ✅ ASSERT
    restore_page.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-05")
@allure.title("📡 Успешная навигация на страницу Sign Up.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_navigation_to_signup(restore_page):
    """
    Сценарий:
    1. Перейти на странцу 'Access Restoration'.
    2. Нажать на кнопку 'Sign up'.
    3. Проверить: происходит навигация, url страницы становится 'signup.html'.
    """

    # ⚡ ACT
    restore_page.click_sign_up()

    # ✅ ASSERT
    restore_page.wait_for_url(data.SIGNUP_URL)


@allure.id("CAS-06")
@allure.title("📡 Валидация hover-эффекта кнопки Sign Up.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_sign_up_button_hover_effect_validation(restore_page):
    """
    Сценарий:
    1. Перейти на странцу 'Access Restoration'.
    2. С помощью ActionChains навести курсор на data-wm-id='sign-up-btn'.
    3. Проверить: CSS-свойство transform содержит scale(1.15).
    """

    # ✅ ASSERT
    restore_page.verify_hover_effects(
        restore_page.sign_up_btn, "Sign Up", expected_scale=1.15
    )
