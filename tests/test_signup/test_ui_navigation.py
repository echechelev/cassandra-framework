import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🟢 Состояние страницы при загрузке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_initial_page_state(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Оценить начальное состояние страницы при загрузке.
    3. Проверить: наличие подзаголовка 'Phase 1: Operator Identity'.
    4. Проверить: поле 'Callsign' пустое и 'readonly'.
    5. Проверить: поле 'Function' пустое и 'readonly'.
    6. Проверить: кнопка 'PROCEED' неактивна (disabled).
    7. Проверить: текст телеметрии '> SYSTEM READY. AWAITING OPERATOR REGISTRATION' синего цвета.
    """

    # ✅ ASSERT
    signup.verify_text(
        {
            signup.page_subtitle: data.PHASE_1_IDENTITY,
            signup.system_telemetry: data.BLUE_TELEMETRY_AWAITING_OPERATOR,
        }
    )
    signup.verify_empty_field_state(
        {
            signup.callsign_input: True,
            signup.function_input: True,
        }
    )
    signup.verify_element_state(signup.proceed_btn, "disabled")
    signup.verify_telemetry_color_not_cassandra(blue=True)


@allure.id("CAS-02")
@allure.title("🟢 Состояние формы на Шаге 2")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_initial_step_2_state(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Ввести 'Nova' в поле 'Full Name', выбрать 'ENGINEER' в поле 'Role', нажать 'PROCEED'.
    3. Проверить: поля 'Access Code', 'Confirm Access Code' и 'Recovery Cipher' пустые.
    4. Проверить: кнопка 'COMPLETE REGISTRATION' неактивна (disabled).
    """

    # 🎬 ARRANGE
    signup.enter_full_name(data.NAME_NOVA)
    signup.select_role(data.ROLE_ENGINEER)
    signup.click_proceed()

    # ✅ ASSERT
    signup.verify_empty_field_state(
        {
            signup.access_code_input: False,
            signup.confirm_access_code_input: False,
            signup.recovery_cipher_input: False,
        }
    )
    signup.verify_element_state(signup.proceed_btn, "disabled")


@allure.id("CAS-03")
@allure.title("⚡ Реактивное состояние кнопки 'PROCEED'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_reactive_button_state(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Ввести <4 символов в поле 'Full Name'.
    3. Выбрать 'ENGINEER' в поле 'Role'.
    4. Проверить: кнопка 'PROCEED' неактивна.
    5. Очистить поле 'Full Name'.
    6. Ввести 4 символа в поле 'Full Name'.
    7. Проверить: кнопка 'PROCEED' становится активной.
    """

    # 🎬 ARRANGE
    signup.enter_full_name(data.FULL_NAME_TOO_SHORT)
    signup.select_role(data.ROLE_ENGINEER)

    # ✅ ASSERT
    signup.verify_element_state(signup.proceed_btn, "disabled")

    # ⚡ ACT
    signup.enter_full_name(name=data.MIN_VALID_LENGTH_STR, clear=True)

    # ✅ ASSERT
    signup.verify_element_state(signup.proceed_btn, "enabled")


@allure.id("CAS-04")
@allure.title("⚡ Реактивное состояние кнопки 'COMPLETE REGISTRATION'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_reactive_complete_button_state(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Ввести 'Nova' в поле 'Full Name', выбрать 'ENGINEER' в поле 'Role', нажать 'PROCEED'.
    3. Ввести < 4 символов в поля 'Access Code', 'Confirm Access Code' и 'Recovery Cipher'.
    4. Проверить: кнопка 'COMPLETE REGISTRATION' неактивна.
    5. Ввести 4 символа в поля 'Access Code', 'Confirm Access Code' и 'Recovery Cipher'.
    6. Проверить: кнопка 'COMPLETE REGISTRATION' становится активной.
    """

    # 🎬 ARRANGE
    signup.enter_full_name(data.NAME_NOVA)
    signup.select_role(data.ROLE_ENGINEER)
    signup.click_proceed()

    # ⚡ ACT
    signup.enter_access_code(data.ACCESS_CODE_TOO_SHORT)
    signup.enter_confirm_access_code(data.ACCESS_CODE_TOO_SHORT)
    signup.enter_recovery_cipher(data.RECOVERY_CIPHER_TOO_SHORT)

    # ✅ ASSERT
    signup.verify_element_state(signup.complete_btn, "disabled")

    # ⚡ ACT
    signup.enter_access_code(data.MIN_VALID_LENGTH_STR)
    signup.enter_confirm_access_code(data.MIN_VALID_LENGTH_STR)
    signup.enter_recovery_cipher(data.MIN_VALID_LENGTH_STR)

    # ✅ ASSERT
    signup.verify_element_state(signup.complete_btn, "enabled")


@allure.id("CAS-05")
@allure.title("🔙 Кнопка BACK возвращает на Шаг 1")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_back_button_to_step_1(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Ввести 'Nova' в поле 'Full Name', выбрать 'ENGINEER' в поле 'Role', нажать 'PROCEED'.
    3. Нажать на кнопку '← BACK TO OPERATOR DATA'.
    4. Проверить: Шаг 1 видим, Шаг 2 скрыт.
    5. Проверить: подзаголовок 'Phase 1: Operator Identity'.
    """

    # 🎬 ARRANGE
    signup.enter_full_name(data.NAME_NOVA)
    signup.select_role(data.ROLE_ENGINEER)
    signup.click_proceed()

    # ⚡ ACT
    signup.click_back_operator_data()

    # ✅ ASSERT
    signup.verify_text(signup.page_subtitle, data.PHASE_1_IDENTITY)


@allure.id("CAS-06")
@allure.title("👁️ Переключение видимости полей пароля")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_toggle_password_visibility(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Ввести 'Nova' в поле 'Full Name', выбрать 'ENGINEER' в поле 'Role', нажать 'PROCEED'.
    3. Ввести текст в поля 'Access Code' и 'Confirm Access Code'.
    4. Нажать кнопки 'Toggle Password' для обоих полей.
    5. Проверить: тип полей меняется с 'password' на 'text'.
    6. Нажать кнопки 'Toggle Password' для обоих полей еще раз.
    7. Проверить: тип полей меняется обратно с 'text' на 'password'.
    """

    # 🎬 ARRANGE
    signup.enter_full_name(data.NAME_NOVA)
    signup.select_role(data.ROLE_ENGINEER)
    signup.click_proceed()

    # ⚡ ACT
    signup.enter_access_code(data.ACCESS_CODE_NOVA)
    signup.enter_confirm_access_code(data.ACCESS_CODE_NOVA)
    signup.click_toggle_access_code()
    signup.click_toggle_confirm_code()

    # ✅ ASSERT
    signup.verify_field_type_after_toggle(access_code=True, expected_type="text")
    signup.verify_field_type_after_toggle(confirm_code=True, expected_type="text")

    # ⚡ ACT
    signup.click_toggle_access_code()
    signup.click_toggle_confirm_code()

    # ✅ ASSERT
    signup.verify_field_type_after_toggle(access_code=True, expected_type="password")
    signup.verify_field_type_after_toggle(confirm_code=True, expected_type="password")


@allure.id("CAS-07")
@allure.title("🔭 Успешная навигация на страницу `Log In`")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_successful_navigation_to_the_log_in(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Нажать на угловую кнопку 'Log In'.
    3. Проверить: URL страницы изменился на 'login.html'.
    """

    # ⚡ ACT
    signup.click_log_in()

    # ✅ ASSERT
    signup.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-08")
@allure.title("🔑 Успешная навигация на страницу `Access Restoration`.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_successful_navigation_to_the_access_restoration(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Нажать на угловую кнопку 'Restore'.
    3. Проверить: URL страницы изменился на 'access-restoration.html'.
    """

    # ⚡ ACT
    signup.click_restore()

    # ✅ ASSERT
    signup.wait_for_url(data.ACCESS_RESTORATION_URL)


@allure.id("CAS-09")
@allure.title("🔭 Валидация hover-эффекта кнопки Log in")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "signup")
@pytest.mark.regress
@pytest.mark.signup
@pytest.mark.ui_navigation
def test_log_in_button_hover_effect_validation(signup):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. С помощью ActionChains навести курсор на data-wm-id='log in-btn'.
    3. Проверить: CSS-свойство transform содержит scale(1.15)
    """

    # ✅ ASSERT
    signup.verify_hover_effects(signup.log_in_btn, "Log in", expected_scale=1.15)
