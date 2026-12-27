import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🛰️ Успешная авторизация пользователя 'AURORA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.success
def test_successful_authorization_aurora(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Ввести валидный позывной 'AURORA' в поле 'Callsign'.
    3. Ввести валидный ключ доступа 'COMET_42' в поле 'Access Code'.
    4. Нажать на кнопку 'Establish Connection'.
    5. Проверить: в 'Telemetry', текст меняется на зелёный цвет.
    6. Проверить: текст '> CONNECTION ESTABLISHED. WELCOME, SPECIALIST AURORA'.
    7. Проверить: данные сохраняются в 'sessionStorage'.
    8. Проверить: открылась страница 'dashboard.html'.
    """

    # 🎬 ARRANGE
    login.enter_callsign(data.CALLSIGN_AURORA)
    login.enter_access_code(data.ACCESS_CODE_AURORA)

    # ⚡ ACT
    login.click_establish_connect()

    # ✅ ASSERT
    login.verify_telemetry_color_not_cassandra(green=True)
    login.verify_text(login.system_telemetry, data.GREEN_TELEMETRY_WELCOME_AURORA)
    login.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA, check_session=True, should_exist=True
    )
    login.wait_for_url(data.DASHBOARD_URL)


@allure.id("CAS-02")
@allure.title("🏅 Успешная авторизация пользователя 'ORION'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.success
def test_successful_authorization_orion(login):
    """
    Сценарий:
    1. Перейти на страницу 'Login Page'.
    2. Ввести валидный позывной 'ORION' в поле 'Callsign'.
    3. Ввести валидный ключ доступа 'NEBULA_7' в поле 'Access Code'.
    4. Нажать на кнопку 'Establish Connection'.
    5. Проверить: в 'Telemetry', текст меняется на зелёный цвет.
    6. Проверить: текст '> CONNECTION ESTABLISHED. WELCOME, COMMANDER ORION'.
    7. Проверить: данные сохраняются в 'sessionStorage'.
    8. Проверить: открылась страница 'dashboard.html'.
    """

    # 🎬 ARRANGE
    login.enter_callsign(data.CALLSIGN_ORION)
    login.enter_access_code(data.ACCESS_CODE_ORION)

    # ⚡ ACT
    login.click_establish_connect()

    # ✅ ASSERT
    login.verify_telemetry_color_not_cassandra(green=True)
    login.verify_text(login.system_telemetry, data.GREEN_TELEMETRY_WELCOME_ORION)
    login.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_ORION, check_session=True, should_exist=True
    )
    login.wait_for_url(data.DASHBOARD_URL)


@allure.id("CAS-03")
@allure.title("⚙️ Успешная авторизация пользователя 'Nova'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.success
def test_successful_authorization_nova(nova_created, login):
    """
    Сценарий:
    1. Перейти на страницу 'Signup page'.
    2. Создать пользователя 'Nova'.
    3. Перейти на страницу 'Login Page'.
    4. Ввести валидный позывной 'NOVA' в поле 'Callsign'.
    5. Ввести валидный ключ доступа 'QUASAR_5' в поле 'Access Code'.
    6. Нажать на кнопку 'Establish Connection'.
    7. Проверить: в 'Telemetry', текст меняется на зелёный цвет.
    8. Проверить: текст '> CONNECTION ESTABLISHED. WELCOME, ENGINEER NOVA'.
    9. Проверить: данные сохраняются в 'sessionStorage'.
    10. Проверить: открылась страница 'dashboard.html'.
    """

    # 🎬 ARRANGE

    # ⚡ ACT
    login.enter_callsign(data.CALLSIGN_NOVA)
    login.enter_access_code(data.ACCESS_CODE_NOVA)
    login.click_establish_connect()

    # ✅ ASSERT
    login.verify_telemetry_color_not_cassandra(green=True)
    login.verify_text(login.system_telemetry, data.GREEN_TELEMETRY_WELCOME_NOVA)
    login.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_NOVA, check_session=True, should_exist=True
    )
    login.wait_for_url(data.DASHBOARD_URL)


@allure.id("CAS-04")
@allure.title("✈️ Успешная авторизация пользователя 'KNOPA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "login")
@pytest.mark.regress
@pytest.mark.login
@pytest.mark.success
def test_successful_authorization_knopa(knopa_restored, login):
    """
    Сценарий:
    1. Перейти на страницу 'Access Restoration page'.
    2. Восстановить ключ доступа пользователю 'KNOPA'.
    3. Перейти на страницу 'Login Page'.
    4. Ввести валидный позывной 'KNOPA' в поле 'Callsign'.
    5. Ввести валидный ключ доступа 'AERO_99' в поле 'Access Code'.
    6. Нажать на кнопку 'Establish Connection'.
    7. Проверить: в 'Telemetry', текст меняется на зелёный цвет.
    8. Проверить: текст '> CONNECTION ESTABLISHED. WELCOME, PILOT KNOPA'.
    9. Проверить: данные сохраняются в 'sessionStorage'.
    10. Проверить: открылась страница 'dashboard.html'.
    """

    # 🎬 ARRANGE
    login.enter_callsign(data.CALLSIGN_KNOPA)
    login.enter_access_code(data.ACCESS_CODE_KNOPA)

    # ⚡ ACT
    login.click_establish_connect()

    # ✅ ASSERT
    login.verify_telemetry_color_not_cassandra(green=True)
    login.verify_text(login.system_telemetry, data.GREEN_TELEMETRY_WELCOME_KNOPA)
    login.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_session=True, should_exist=True
    )
    login.wait_for_url(data.DASHBOARD_URL)
