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
def test_initial_page_state(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Проверить: виден подзаголовок 'Access Restoration Protocol'.
    3. Проверить: поля 'Callsign', 'Recovery Cipher', 'New Access Code', 'Confirm Access Code' пустые.
    4. Проверить: кнопка 'RESTORE ACCESS' неактивна (disabled).
    5. Проверить: телеметрия синего цвета с текстом '> SYSTEM READY. AWAITING RESTORATION PROTOCOL'.
    """

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(blue=True)
    restore.verify_text(
        {
            restore.page_subtitle: data.RESTORATION_PROTOCOL,
            restore.system_telemetry: data.BLUE_TELEMETRY_AWAITING_RESTORATION,
        }
    )
    restore.verify_empty_field_state(
        {
            restore.callsign_input: False,
            restore.recovery_cipher_input: False,
            restore.new_access_code_input: False,
            restore.confirm_access_code_input: False,
        }
    )
    restore.verify_element_state(restore.restore_access_btn, expected_state="disabled")


@allure.id("CAS-02")
@allure.title("⚡ Реактивное состояние кнопки 'RESTORE ACCESS'.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_reactive_button_state(restore):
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
    restore.enter_callsign(data.CALLSIGN_TOO_SHORT)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_TOO_SHORT)
    restore.enter_new_access_code(data.ACCESS_CODE_TOO_SHORT)
    restore.enter_confirm_access_code(data.ACCESS_CODE_TOO_SHORT)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")

    # ⚡ ACT
    restore.enter_callsign(data.CALLSIGN_MIN_VALID_4_CHARS, clear=True)
    restore.enter_recovery_cipher(data.MIN_VALID_LENGTH_STR, clear=True)
    restore.enter_new_access_code(data.MIN_VALID_LENGTH_STR, clear=True)
    restore.enter_confirm_access_code(data.MIN_VALID_LENGTH_STR, clear=True)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "enabled")


@allure.id("CAS-03")
@allure.title("👁️ Переключение видимости полей пароля")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_toggle_access_code_visibility(restore):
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
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore.click_toggle_new_access_code()
    restore.click_toggle_confirm_access_code()

    # ✅ ASSERT
    restore.verify_attribute(
        {
            restore.new_access_code_input: "text",
            restore.confirm_access_code_input: "text",
        },
        attr_name="type",
    )

    # ⚡ ACT
    restore.click_toggle_new_access_code()
    restore.click_toggle_confirm_access_code()

    # ✅ ASSERT
    restore.verify_attribute(
        {
            restore.new_access_code_input: "password",
            restore.confirm_access_code_input: "password",
        },
        attr_name="type",
    )


@allure.id("CAS-04")
@allure.title("📡 Валидация hover-эффекта кнопки Sign Up.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.ui_navigation
def test_sign_up_button_hover_effect_validation(restore):
    """
    Сценарий:
    1. Перейти на странцу 'Access Restoration'.
    2. С помощью ActionChains навести курсор на data-wm-id='sign-up-btn'.
    3. Проверить: CSS-свойство transform содержит scale(1.15).
    """

    # ✅ ASSERT
    restore.verify_hover_effects(restore.sign_up_btn, "Sign Up", expected_scale=1.15)


@allure.id("CAS-05")
@allure.title("📏 Позывной короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_callsign_less_than_min_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Restore Page'.
    2. Ввести 3 символа в поле 'Callsign'.
    2. Ввести валидный позывной в поле 'Callsign'.
    3. Ввести валидное кодовое слово 'AERO' в поле 'Recovery Cipher'.
    3. Ввести валидный ключ доступа в поля 'New Access Code' и 'Confirm Access Code'.
    4. Проверить: кнопка `RESTORE ACCESS` остаётся неактивной `disabled`.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_TOO_SHORT)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("CAS-06")
@allure.title("📏 Шифр восстановления короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_recovery_cipher_less_than_min_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Ввести валидный позывной 'KNOPA' в поле 'Callsign'.
    3. Ввести 3 символа в поле 'Recovery Cipher'.
    4. Ввести валидный ключ доступа 'AERO_99' в поле 'New Access Code'.
    5. Ввести валидный ключ доступа 'AERO_99' в поле 'Confirm Access Code'.
    6. Проверить: кнопка 'RESTORE ACCESS' остаётся неактивной 'disabled'.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_TOO_SHORT)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("CAS-07")
@allure.title("📏 Новый код доступа короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_new_access_code_less_than_min_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Ввести валидный позывной 'KNOPA' в поле 'Callsign'.
    3. Ввести валидный шифр 'AERO' в поле 'Recovery Cipher'.
    4. Ввести 3 символа в поле 'New Access Code'.
    5. Ввести валидный код доступа 'AERO_99' в поле 'Confirm Access Code'.
    6. Проверить: кнопка 'RESTORE ACCESS' остаётся неактивной 'disabled'.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_TOO_SHORT)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("CAS-08")
@allure.title("📏 Код подтверждения короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_confirm_access_code_less_than_min_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Ввести валидный позывной 'KNOPA' в поле 'Callsign'.
    3. Ввести валидный шифр 'AERO' в поле 'Recovery Cipher'.
    4. Ввести валидный код доступа 'AERO_99' в поле 'New Access Code'.
    5. Ввести 3 символа в поле 'Confirm Access Code'.
    6. Проверить: кнопка 'RESTORE ACCESS' остаётся неактивной 'disabled'.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_TOO_SHORT)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("CAS-09")
@allure.title("🚫 Превышение максимальной длины Callsign >100")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_callsign_exceeds_max_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Попытаться ввести >100 в поле 'Callsign'.
    3. Проверить: в поле 'Callsign' остается не более 100 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.callsign_input, max_length=100)


@allure.id("CAS-10")
@allure.title("🚫 Превышение максимальной длины Recovery Cipher >100")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_recovery_cipher_exceeds_max_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Попытаться ввести >100 в поле 'Recovery Cipher'.
    3. Проверить: в поле 'Recovery Cipher' остается не более 100 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.recovery_cipher_input, max_length=100)


@allure.id("CAS-11")
@allure.title("🚫 Превышение максимальной длины New Access Code >30")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_new_access_code_exceeds_max_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Попытаться ввести >30 в поле 'New Access Code'.
    3. Проверить: в поле 'New Access Code' остается не более 30 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.new_access_code_input, max_length=30)


@allure.id("CAS-12")
@allure.title("🚫 Превышение максимальной длины Confirm Access Code >30")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.regress
@pytest.mark.access_restoration
@pytest.mark.validation
def test_confirm_access_code_exceeds_max_length(restore):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration'.
    2. Попытаться ввести >30 в поле 'Confirm Access Code'.
    3. Проверить: в поле 'Confirm Access Code' остается не более 30 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.confirm_access_code_input, max_length=30)
