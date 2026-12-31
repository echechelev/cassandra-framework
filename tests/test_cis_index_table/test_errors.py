import allure
import pytest

from pages.cis_index_table import CisIndexTablePage
from tests import data


@allure.id("CIS-ERR-01")
@allure.title("🚫 Редирект при отсутствии данных в sessionStorage")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.errors
def test_access_denied_redirect_on_empty_storage():
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Очистить sessionStorage (удалить currentUser).
    3. Перейти на страницу "cis-index-table.html" и перезагрузить её.
    4. Проверить: текст и цвет телеметрии (ошибка доступа).
    5. Проверить: происходит автоматический редирект на "login.html".
    """

    # ⚡ ACT
    cis = CisIndexTablePage()
    cis.open_unauthenticated(data.CIS_INDEX_TABLE_URL)

    # ✅ ASSERT
    cis.verify_telemetry_message_color(red=True)
    cis.verify_text(cis.system_telemetry, data.RED_TELEMETRY_ACCESS_DENIED)
    cis.wait_for_url(data.LOGIN_URL)


@allure.id("CIS-ERR-02")
@allure.title("💥  Обработка поврежденных данных в 'sessionStorage'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.errors
def test_redirect_corrupted_session(login):
    """
    Сценарий:
    1. Перейти на страницу "login.html".
    2. Установить в sessionStorage невалидный JSON под ключом 'currentUser'.
    3. Перейти на страницу "cis-index-table.html".
    4. Проверить: текст и цвет телеметрии.
    5. Проверить: происходит редирект на "login.html".
    6. Проверить: ключ 'currentUser' удалён из sessionStorage после редиректа.
    """

    # ⚡ ACT
    login.set_corrupted_user_data(check_session=True)

    cis = CisIndexTablePage()
    cis.open()

    # ✅ ASSERT
    cis.verify_telemetry_message_color(red=True)
    cis.verify_text(cis.system_telemetry, data.RED_TELEMETRY_DATA_CORRUPTED)
    cis.wait_for_url(data.LOGIN_URL)
    cis.verify_user_data_in_storage(check_session=True, should_exist=False)


@allure.id("CIS-ERR-03")
@allure.title("🚫 Попытка запуска сканирования без выбранной планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.errors
def test_attempt_to_scan_without_selected_planet(cis):
    """
    Сценарий:
    1. Проверить: текст в зоне сканера.
    2. Проверить: кнопка "ANALYZE CIS" заблокирована.
    """

    # ✅ ASSERT
    cis.verify_text(cis.scanner_empty, data.CIS_TEXT_DEEP_SCAN_READY)
    cis.verify_element_state(cis.analyze_cis_btn, 'disabled')


@allure.id("CIS-ERR-04")
@allure.title("⚠️ Попытка добавления дубликата планеты в архив")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.errors
def test_attempt_to_add_duplicate_planet_to_archive(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться результата сканирования.
    3. Проверить: запись о планете добавлена в архив.
    4. Нажать кнопку "ADD PLANET" и выбрать ту же самую планету.
    5. Проверить: текст всплывающего сообщения о дубликате.
    """

    # ⚡ ACT 1:
    cis.add_and_scan_planets([data.EARTH_NAME])

    # ✅ ASSERT 1:
    cis.verify_planet_in_archive(data.EARTH_NAME)

    # ⚡ ACT 2:
    cis.click_add_planet()
    cis.select_planet(data.EARTH_NAME, wait_for_close=False)

    # ✅ ASSERT 2:
    cis.verify_text(cis.toast_message, data.CIS_ERROR_RESULT_IN_ARCHIVE)


@allure.id("CIS-ERR-05")
@allure.title("⚠️ Попытка очистки пустого архива")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.errors
def test_attempt_to_clear_an_empty_scan_archive(cis):
    """
    Сценарий:
    1. Оценить начальное состояние пустого архива.
    2. Проверить: кнопка "CLEAR ALL" неактивна.
    3. Попытаться кликнуть на кнопку "CLEAR ALL".
    4. Проверить: модальное окно подтверждения удаления не открывается.
    """

    # ✅ ASSERT 1:
    cis.verify_element_state(cis.clear_all_btn, 'disabled')

    # ⚡ ACT 1:
    cis.try_click_disabled_button(cis.clear_all_btn)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.confirm_delete_modal, "hidden")
