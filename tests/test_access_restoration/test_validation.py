import allure
import pytest

from tests import data


@allure.id("AR-VAL-01")
@allure.title("📋 Состояние страницы при загрузке")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_initial_page_state(restore):
    """
    Сценарий:
    1. Проверить: виден подзаголовок формы восстановления.
    2. Проверить: текст и цвет телеметрии.
    3. Проверить: поля 'Callsign' и 'Recovery Cipher' изначально пустые.
    4. Проверить: поля 'New Access Code' и 'Confirm Access Code' изначально пустые.
    5. Проверить: кнопка 'RESTORE ACCESS' неактивна.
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


@allure.id("AR-VAL-02")
@allure.title("⚡ Активация кнопки 'RESTORE ACCESS' при валидных данных.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_restore_access_button_becomes_enabled(restore):
    """
    Сценарий:
    1. Ввести валидные данные, 4 и более символов, во все поля формы.
    2. Проверить: кнопка "RESTORE ACCESS" становится активной.
    """

    # ⚡ ACT
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "enabled")


@allure.id("AR-VAL-03")
@allure.title("📏 Позывной короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_callsign_less_than_min_length(restore):
    """
    Сценарий:
    1. Ввести 3 символа в поле "Callsign".
    2. Ввести валидный шифр восстановления в поле "Recovery Cipher".
    3. Ввести валидный код доступа в поле "New Access Code".
    4. Ввести валидный код доступа в поле "Confirm Access Code".
    5. Проверить: кнопка "RESTORE ACCESS" остаётся неактивной.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_TOO_SHORT)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("AR-VAL-04")
@allure.title("📏 Шифр восстановления короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_recovery_cipher_less_than_min_length(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле "Callsign".
    2. Ввести 3 символа в поле "Recovery Cipher".
    3. Ввести валидный код доступа в поле "New Access Code".
    4. Ввести валидный код доступа в поле "Confirm Access Code".
    5. Проверить: кнопка "RESTORE ACCESS" остаётся неактивной.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_TOO_SHORT)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("AR-VAL-05")
@allure.title("📏 Новый код доступа короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_new_access_code_less_than_min_length(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле "Callsign".
    2. Ввести валидный шифр восстановления в поле "Recovery Cipher".
    3. Ввести 3 символа в поле "New Access Code".
    4. Ввести валидный код доступа в поле "Confirm Access Code".
    5. Проверить: кнопка "RESTORE ACCESS" остаётся неактивной.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_TOO_SHORT)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("AR-VAL-06")
@allure.title("📏 Код подтверждения короче минимальной длины")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_confirm_access_code_less_than_min_length(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле "Callsign".
    2. Ввести валидный шифр восстановления в поле "Recovery Cipher".
    3. Ввести валидный код доступа в поле "New Access Code".
    4. Ввести 3 символа в поле "Confirm Access Code".
    5. Проверить: кнопка "RESTORE ACCESS" остаётся неактивной.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_TOO_SHORT)

    # ✅ ASSERT
    restore.verify_element_state(restore.restore_access_btn, "disabled")


@allure.id("AR-VAL-07")
@allure.title("🚫 Превышение максимальной длины Callsign >100")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_callsign_exceeds_max_length(restore):
    """
    Сценарий:
    1. Ввести более 100 символов в поле "Callsign".
    2. Проверить: поле "Callsign" принимает не более 100 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.callsign_input, max_length=100)


@allure.id("AR-VAL-08")
@allure.title("🚫 Превышение максимальной длины Recovery Cipher >100")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_recovery_cipher_exceeds_max_length(restore):
    """
    Сценарий:
    1. Ввести более 100 символов в поле "Recovery Cipher".
    2. Проверить: поле "Recovery Cipher" принимает не более 100 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.recovery_cipher_input, max_length=100)


@allure.id("AR-VAL-09")
@allure.title("🚫 Превышение максимальной длины New Access Code >30")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_new_access_code_exceeds_max_length(restore):
    """
    Сценарий:
    1. Ввести более 30 символов в поле "New Access Code".
    2. Проверить: поле "New Access Code" принимает не более 30 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.new_access_code_input, max_length=30)


@allure.id("AR-VAL-10")
@allure.title("🚫 Превышение максимальной длины Confirm Access Code >30")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_confirm_access_code_exceeds_max_length(restore):
    """
    Сценарий:
    1. Ввести более 30 символов в поле "Confirm Access Code".
    2. Проверить: поле "Confirm Access Code" принимает не более 30 символов.
    """

    # ✅ ASSERT
    restore.verify_max_length(element=restore.confirm_access_code_input, max_length=30)


@allure.id("AR-VAL-11")
@allure.title("👁️ Переключение видимости полей пароля")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.validation
def test_toggle_access_code_visibility(restore):
    """
    Сценарий:
    1. Ввести валидный код доступа в поле "New Access Code".
    2. Ввести валидный код доступа в поле "Confirm Access Code".
    3. Нажать кнопку "Toggle Password".
    4. Проверить: символы в полях отображаются открытым текстом.
    5. Повторно нажать кнопку "Toggle Password".
    6. Проверить: символы в полях скрываются, заменяются на звездочки.
    """

    # 🎬 ARRANGE
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT 1:
    restore.click_toggle_new_access_code()
    restore.click_toggle_confirm_access_code()

    # ✅ ASSERT 1:
    restore.verify_attribute(
        {
            restore.new_access_code_input: "text",
            restore.confirm_access_code_input: "text",
        },
        attr_name="type",
    )

    # ⚡ ACT 2:
    restore.click_toggle_new_access_code()
    restore.click_toggle_confirm_access_code()

    # ✅ ASSERT 2:
    restore.verify_attribute(
        {
            restore.new_access_code_input: "password",
            restore.confirm_access_code_input: "password",
        },
        attr_name="type",
    )
