import allure
import pytest

from tests import data


@allure.id("AR-FUN-01")
@allure.title("💾 Проверка данных в localStorage после успеха")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.functional
def test_data_saved_in_localstorage(restore):
    """
    Сценарий:
    1. Ввести валидный позывной в поле 'Callsign'.
    2. Ввести валидный шифр восстановления в поле 'Recovery Cipher'.
    3. Ввести валидный код доступа в поле 'New Access Code'.
    4. Ввести валидный код доступа в поле 'Confirm Access Code'.
    5. Нажать кнопку 'RESTORE ACCESS'.
    6. Проверить: в localStorage['restoredUsers'] появляется запись с ключом введенного позывного.
    """

    # 🎬 ARRANGE
    restore.enter_callsign(data.CALLSIGN_KNOPA)
    restore.enter_recovery_cipher(data.RECOVERY_CIPHER_KNOPA)
    restore.enter_new_access_code(data.ACCESS_CODE_KNOPA)
    restore.enter_confirm_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    restore.click_restore_access()

    # ✅ ASSERT
    restore.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_local=True
    )


@allure.id("AR-FUN-02")
@allure.title("🔭 Успешная навигация на страницу Log In.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.functional
def test_navigation_to_login(restore):
    """
    Сценарий:
    1. Нажать на кнопку 'Log in'.
    2. Проверить: происходит переход на страницу авторизации.
    """

    # ⚡ ACT
    restore.click_log_in()

    # ✅ ASSERT
    restore.wait_for_url(data.LOGIN_URL)


@allure.id("AR-FUN-03")
@allure.title("📡 Успешная навигация на страницу Sign Up.")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "access_restoration")
@pytest.mark.access_restoration
@pytest.mark.regress
@pytest.mark.functional
def test_navigation_to_signup(restore):
    """
    Сценарий:
    1. Нажать кнопку 'Sign up'.
    2. Проверить: происходит переход на страницу регистрации.
    """

    # ⚡ ACT
    restore.click_sign_up()

    # ✅ ASSERT
    restore.wait_for_url(data.SIGNUP_URL)
