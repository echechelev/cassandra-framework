import allure
import pytest

from tests import data


@allure.id("CAS-01")
@allure.title("🚀 Полная последовательность активации 'Uplink'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_full_uplink_activation_sequence(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Проверить: кнопка 'Uplink Button' становится неактивной, серой, теряет пульсацию.
    5. Проверить: кнопка 'Logout' и 5 центральных кнопок приобретают класс 'panel-online', кликабельные,
    яркие с неоновым свечением.
    6. Проверить: 'Role Panel' и 'User Panel' переключаются в 'panel-online'.
    7. Проверить: текст 'Telemetry' становится зеленым и содержит фразу 'SYSTEM READY FOR WORK'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()

    # ⚡ ACT
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ✅ ASSERT
    aurora.verify_uplink_button_disabled()
    aurora.verify_uplink_buttons_activated()
    aurora.verify_telemetry_color_with_cassandra(green=True)
    aurora.verify_text(
        aurora.system_telemetry,
        data.GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK,
    )


@allure.id("CAS-02")
@allure.title("🌑 Успешный выход из системы для 'AURORA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_logout_aurora_success(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Logout Button'.
    5. Проверить: ключ currentUser из 'sessionStorage' удален.
    6. Проверить: открывается страница 'login.html'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.click_logout()

    # ✅ ASSERT
    aurora.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA, check_session=True, should_exist=False
    )
    aurora.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-03")
@allure.title("🌑 Успешный выход из системы для 'ORION'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_logout_orion_success(orion):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'ORION''.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    4. Нажать на кнопку 'Logout Button'.
    5. Проверить: ключ currentUser из 'sessionStorage' удален.
    6. Проверить: открывается страница 'login.html'.
    """

    # 🎬 ARRANGE
    orion.click_uplink()
    orion.wait_for_uplink_complete(data.CALLSIGN_ORION)

    # ⚡ ACT
    orion.click_logout()

    # ✅ ASSERT
    orion.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_ORION, check_session=True, should_exist=False
    )
    orion.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-04")
@allure.title("🌑 Успешный выход из системы для 'NOVA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_logout_nova_success(nova):
    """
    Сценарий:
    1. Перейти на страницу 'Signup Page' и создать пользователя 'NOVA'.
    2. Выполнить авторизацию под пользователем 'NOVA'.
    3. Перейти на страницу 'Dashboard Page'.
    4. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    5. Нажать на кнопку 'Logout Button'.
    6. Проверить: ключ currentUser из 'sessionStorage удален'.
    7. Проверить: ключ 'registeredUsers' из 'localStorage' остался.
    8. Проверить: открывается страница 'login.html'.
    """

    # 🎬 ARRANGE
    nova.click_uplink()
    nova.wait_for_uplink_complete(data.CALLSIGN_NOVA)

    # ⚡ ACT
    nova.click_logout()

    # ✅ ASSERT
    nova.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_NOVA, check_session=True, should_exist=False
    )
    nova.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_NOVA, check_local=True, should_exist=True
    )
    nova.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-05")
@allure.title("🌑 Успешный выход из системы для 'KNOPA'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_logout_knopa_success(knopa):
    """
    Сценарий:
    1. Перейти на страницу 'Restore page' и восстановить доступ пользователю 'KNOPA'.
    2. Выполнить авторизацию под пользователем 'KNOPA''
    3. Перейти на страницу 'Dashboard Page'.
    4. Нажать на кнопку 'Uplink Button'. Дождаться завершения анимации (100%).
    5. Нажать на кнопку 'Logout Button'.
    6. Проверить: ключ currentUser из 'sessionStorage удален'.
    7. Проверить: ключ restoredUsers из 'localstorage' остался.
    8. Проверить: открывается страница 'login.html'.
    """

    # 🎬 ARRANGE
    knopa.click_uplink()
    knopa.wait_for_uplink_complete(data.CALLSIGN_KNOPA)

    # ⚡ ACT
    knopa.click_logout()

    # ✅ ASSERT
    knopa.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_session=True, should_exist=False
    )
    knopa.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_KNOPA, check_local=True, should_exist=True
    )
    knopa.wait_for_url(data.LOGIN_URL)


@allure.id("CAS-06")
@allure.title("🔄  Корректная переинициализация дашборда при восстановлении из bfcache")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.regress
@pytest.mark.dashboard
@pytest.mark.workflows
def test_bfcache_restore_reinitialization(aurora):
    """
    Сценарий:
    1. Выполнить авторизацию под пользователем 'AURORA'.
    2. Перейти на страницу 'Dashboard Page'.
    3. Нажать на кнопку 'Uplink' и дождаться полной инициализации (100%).
    4. Нажать на кнопку 'Galaxy Map'.
    5. Нажать кнопку 'Назад' в браузере.
    6. Проверить: в 'sessionStorage' присутствует ключ 'currentUser'.
    7. Проверить: кнопки 'Planet Bar' активны (имеют класс 'panel-online').
    8. Проверить: текст телеметрии содержит 'SYSTEM READY FOR WORK'.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.wait_for_uplink_complete(data.CALLSIGN_AURORA)

    # ⚡ ACT
    aurora.click_galaxy_map()
    aurora.click_browser_back()

    # ✅ ASSERT
    aurora.verify_user_data_in_storage(
        expected_callsign=data.CALLSIGN_AURORA, check_session=True, should_exist=True
    )
    aurora.verify_uplink_buttons_activated()
    aurora.verify_text(
        aurora.system_telemetry,
        data.GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK,
    )
