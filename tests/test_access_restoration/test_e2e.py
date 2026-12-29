import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("✅ Успешное восстановление доступа для KNOPA")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_restoration_happy_path_knopa(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести валидный шифр восстановления в поле 'Recovery Cipher'.
    3. Ввести валидный код доступа в поле 'New Access Code'.
    4. Ввести валидный код доступа в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: заголовок модального окна.
    7. Проверить: текст  и цвет телеметрии.
    8. Проверить: данные в модальном окне сводки корректны.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.NAME_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore.click_restore_access()

    # ✅ ASSERT
    restore.verify_telemetry_color_not_cassandra(green=True)
    restore.verify_text(
        {
            restore.success_message: data.PROTOCOL_VERIFIED,
            restore.system_telemetry: data.GREEN_TELEMETRY_RESTORATION_COMPLETE,
        }
    )
    restore.verify_text(
        {
            restore.sum_callsign: data.CALLSIGN_KNOPA,
            restore.sum_role: data.ROLE_DISPLAY_PILOT,
            restore.sum_function: data.FUNCTION_PILOT,
            restore.sum_id: data.OPERATOR_ID_KNOPA,
            restore.sum_new_code: data.ACCESS_CODE_KNOPA,
        }
    )
