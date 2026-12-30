import allure
import pytest

from tests import data


@allure.id("AR-ERR-01")
@allure.title("🔑 Неверный новый код доступа")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_invalid_new_access_code(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести валидный шифр восстановления в поле 'Recovery Cipher'.
    3. Ввести невалидный код доступа в поле 'New Access Code'.
    4. Ввести невалидный код в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: текст и цвет телеметрии.
    7. Проверить: текст блока ошибки.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_WRONG)
    restore.enter_confirm_access_code(data.ACCESS_CODE_WRONG)

    # ⚡ ACT
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.error_message: data.RED_ERROR_SECURITY_FAILED,
            restore.system_telemetry: data.RED_TELEMETRY_RESTORATION_ABORTED,
        }
    )


@allure.id("AR-ERR-02")
@allure.title("🔑 Несовпадение новых кодов доступа")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_access_codes_mismatch(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести валидный шифр востановления поле 'Recovery Cipher'.
    3. Ввести валдиный код доступа в поле 'New Access Code'.
    4. Ввести невалдиный код доступа в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: текст и цвет телеметрии.
    7. Проверить: текст блока ошибки.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_WRONG)

    # ⚡ ACT
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.error_message: data.RED_ERROR_SECURITY_FAILED,
            restore.system_telemetry: data.RED_TELEMETRY_RESTORATION_ABORTED,
        }
    )


@allure.id("AR-ERR-03")
@allure.title("🔐 Неверный шифр восстановления")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_invalid_recovery_cipher(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести невалидный шифр восстановления в поле 'Recovery Cipher'.
    3. Ввести валидный код доступа в поле 'New Access Code'.
    4. Ввести валидный код доступа в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: текст и цвет телеметрии.
    7. Проверить: текст блока ошибки.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_WRONG)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.error_message: data.RED_ERROR_SECURITY_FAILED,
            restore.system_telemetry: data.RED_TELEMETRY_RESTORATION_ABORTED,
        }
    )


@allure.id("AR-ERR-04")
@allure.title("🔁 Попытка повторного восстановления доступа")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_user_already_restored(restore):
    """
    Сценарий:
    1. Ввести валидные позывной и шифр восстановления в поля 'Callsign' и 'Recovery Cipher'.
    2. Ввести валидные коды доступа в поля 'New Access Code' и 'Confirm Access Code'.
    3. Нажать кнопку 'RESTORE ACCESS'.
    4. Проверить: в localStorage['restoredUsers'] появилась запись с ключом введенного позывного.
    5. Обновить страницу (F5).
    6. Повторно ввести валидные позывной, шифр восстановления и коды доступа.
    7. Нажать кнопку 'RESTORE ACCESS'.
    8. Проверить: текст и цвет телеметрии.
    9. Проверить: текст блока ошибки.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT 1:
    restore.click_restore_access()

    # ✅ ASSERT 1:
    restore.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_local=True
    )

    # ⚡ ACT 2:
    restore.click_refresh_page()
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT 2:
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.error_message: data.RED_ERROR_ALREADY_RESTORED,
            restore.system_telemetry: data.RED_TELEMETRY_OPERATOR_RESTORED,
        }
    )


@allure.id("AR-ERR-05")
@allure.title("🚫 Попытка восстановления для неизвестного оператора")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_access_restoration_unknown_callsign(restore):
    """
    Сценарий:
    1. Ввести невалидный позывной в поле 'Callsign'.
    2. Ввести валидный шифр восстановления в поле 'Recovery Cipher'.
    3. Ввести валидный код доступа в поле 'New Access Code'.
    4. Ввести валидный код доступа в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: текст и цвет телеметрии.
    7. Проверить: текст блока ошибки.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_WRONG)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.error_message: data.RED_ERROR_ACCESS_RECOVERY,
            restore.system_telemetry: data.RED_TELEMETRY_RESTORATION_ABORTED,
        }
    )


@allure.id("AR-ERR-06")
@allure.title("🛡️ SQL-инъекция в поле Callsign")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_sql_injection_in_callsign(restore):
    """
    Сценарий:
    1. Ввести SQL-инъекцию в поле 'Callsign'.
    2. Проверить: фронтенд автоматически отсекает спецсимволы в поле 'Callsign'.
    3. Ввести валидный шифр восстановления в поле 'Recovery Cipher'.
    4. Ввести валидный код доступа в поле 'New Access Code'.
    5. Ввести валидный код доступа в поле 'Confirm Access Code'.
    6. Нажать кнопку 'RESTORE ACCESS'.
    7. Проверить: текст и цвет телеметрии.
    8. Проверить: текст блока ошибки.
    9. Проверить: данные не сохраняются в `localStorage`.
    """

    # ⚡ ACT 1:
    restore.enter_callsign(data.SQL_INJECTION_PAYLOAD)

    # ✅ ASSERT 1:
    restore.verify_text(restore.callsign_input, data.SQL_INJECTION_SANITIZED_CALLSIGN)

    # ⚡ ACT 2:
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)
    restore.click_restore_access(wait_for_success=False)

    # ✅ ASSERT 2:
    restore.verify_telemetry_color_not_cassandra(red=True)
    restore.verify_text(
        {
            restore.system_telemetry: data.RED_TELEMETRY_RESTORATION_ABORTED,
            restore.error_message: data.RED_ERROR_ACCESS_RECOVERY,
        }
    )
    restore.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_local=True, should_exist=False
    )


@allure.id("AR-ERR-07")
@allure.title("🛡️ SQL-инъекция в поле Recovery Cipher")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.errors
def test_sql_injection_in_recovery_cipher(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести SQL-инъекцию в поле 'Recovery Cipher'.
    3. Проверить: фронтенд автоматически отсекает спецсимволы и цифры в поле 'Recovery Cipher'.
    4. Ввести валидный код доступа в поле 'New Access Code'.
    5. Ввести валидный код доступа в поле 'Confirm Access Code'.
    6. Проверить: кнопка "RESTORE ACCESS" остаётся неактивной.
    7. Проверить: данные не сохраняются в `localStorage`.
    """

    # ⚡ ACT 1:
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.SQL_INJECTION_PAYLOAD)

    # ✅ ASSERT 1:
    restore.verify_text(
        restore.recovery_cipher_input, data.SQL_INJECTION_SANITIZED_CIPHER
    )

    # ⚡ ACT 2:
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ✅ ASSERT 2:
    restore.verify_element_state(restore.restore_access_btn, "disabled")
    restore.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_local=True, should_exist=False
    )
