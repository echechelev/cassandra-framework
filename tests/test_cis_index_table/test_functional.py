import allure
import pytest

from tests import data


@allure.id("CIS-FUN-01")
@allure.title("🪐 Открытие модального окна выбора планеты")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_verify_planet_selector_modal_opens_correctly(cis):
    """
    Сценарий:
    1. Нажать кнопку "ADD PLANET".
    2. Проверить: текст заголовка модального окна.
    3. Проверить: в списке видна хотя бы 1 планете каждой из 6 звезд.
    """

    # ⚡ ACT
    cis.click_add_planet()

    # ✅ ASSERT
    cis.verify_text(
        cis.planet_selector_modal,
        data.CIS_PLANET_MODAL_TEXT,
    )
    cis.verify_element_visibility_list(
        cis.planet_labels,
        [
            data.EPSILON_ERIDANI_C_NAME,
            data.TEEGARDEN_B_NAME,
            data.PROXIMA_B_NAME,
            data.TAU_CETI_E_NAME,
            data.MERCURY_NAME,
            data.TRAPPIST_1B_NAME,
        ],
        expected_state="visible",
    )


@allure.id("CIS-FUN-02")
@allure.title("📋 Открытие и проверка содержимого модального окна INDEX INFO")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_open_and_verify_index_info_modal(cis):
    """
    Сценарий:
    1. Нажать кнопку "INDEX INFO".
    2. Проверить: заголовок модального окна содержит текст "CIS SCAN PARAMETERS".
    3. Проверить: в списке параметров отображается "HABITABLE ZONE".
    4. Проверить: в списке параметров отображается "CLIMATE".
    5. Проверить: в списке параметров отображается "STAR RADIATION".
    """

    # ⚡ ACT
    cis.click_index_info()

    # ✅ ASSERT
    cis.verify_text_list(
        cis.scan_info_modal,
        expected_texts=[
            data.CIS_INFO_MODAL_TEXT,
            data.CIS_INFO_MODAL_HABITABLE_ZONE,
            data.CIS_INFO_MODAL_CLIMATE,
            data.CIS_INFO_MODAL_STAR_RADIATION,
        ],
    )


@allure.id("CIS-FUN-03")
@allure.title("📐 Открытие и проверка содержимого модального окна CIS FORMULA")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_cis_formula_modal_content(cis):
    """
    Сценарий:
    1. Нажать кнопку "CIS FORMULA".
    2. Проверить: текст заголовка модального окна.
    3. Проверить: в модальном окне отображаются разделы методики расчета CIS.
    """

    # ⚡ ACT
    cis.click_cis_formula()

    # ✅ ASSERT
    cis.verify_text_list(
        cis.cis_formula_modal,
        expected_texts=[
            data.CIS_FORMULA_MODAL_TEXT,
            data.CIS_FORMULA_METHODOLOGY_TEXT,
            data.CIS_FORMULA_WEIGHTED_TEXT,
            data.CIS_FORMULA_MAGNETIC_TEXT,
            data.CIS_FORMULA_EXAMPLE_TEXT,
        ],
    )


@allure.id("CIS-FUN-04")
@allure.title("🪐 Успешный выбор планеты и переход зоны сканера в активное состояние")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_select_planet_and_activate_scanner(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Проверить: зона сканера перешла в активное состояние и отображается.
    3. Проверить: пустое состояние сканера ("DEEP SCAN TERMINAL READY") скрыто.
    4. Проверить: название выбранной планеты отображается в заголовке зоны сканирования.
    5. Проверить: кнопка "ANALYZE CIS" становится активной (enabled).
    """

    # ⚡ ACT
    cis.click_add_planet()
    cis.select_planet(data.MARS_NAME)

    # ✅ ASSERT
    cis.verify_element_visibility(
        {
            cis.scanner_empty: "hidden",
            cis.scanner_active: "visible",
        }
    )
    cis.verify_text(cis.scan_planet_name, data.MARS_NAME)
    cis.verify_element_state(cis.analyze_cis_btn, "enabled")


@allure.id("CIS-FUN-05")
@allure.title("🗃️ Автоматическая сортировка архива по убыванию CIS")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_archive_sort_by_cis_desc(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Отсканировать еще 2 планеты.
    4. Проверить: сортировка результатов по убыванию % CIS.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.VENUS_NAME, data.MARS_NAME, data.EARTH_NAME])

    # ✅ ASSERT
    cis.verify_archive_sorted_by_score_descending()


@allure.id("CIS-FUN-06")
@allure.title("📂 Проверка открытия деталей (Details) из архива")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_open_planet_details_from_archive(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. В архиве нажать кнопку "DETAILS" у записи отсканированной планеты.
    4. Проверить: текст заголовка модального окна.
    5. Проверить: в поле "DESCRIPTION" отображается описание планеты.
    6. Проверить: в поле "WARNING" отображается предупреждение о планете.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.VENUS_NAME])

    # ⚡ ACT
    cis.click_details_for_planet(data.VENUS_NAME)

    # ✅ ASSERT
    cis.verify_text(
        {
            cis.details_planet_name: data.VENUS_NAME,
            cis.details_description: data.VENUS_CIS_DESCRIPTION,
            cis.details_warning: data.VENUS_CIS_WARNING,
        }
    )


@allure.id("CIS-FUN-07")
@allure.title("🗑️ Корректная работа кнопки DELETE для одной записи")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_archive_delete_single(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. В архиве нажать кнопку "DELETE" у записи отсканированной планеты.
    4. В модальном окне нажать кнопку "DELETE".
    5. Проверить: запись о планете удалена из архива.
    6. Проверить: текст в зоне архива.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.TRAPPIST_1C_NAME])

    # ⚡ ACT
    cis.click_delete_for_planet(data.TRAPPIST_1C_NAME)
    cis.click_confirm_delete(delete_modal=True)

    # ✅ ASSERT
    cis.verify_planet_in_archive(data.TRAPPIST_1C_NAME, should_exist=False)
    cis.verify_text(cis.archive_list, data.CIS_NO_SCAN_ARCHIVE)


@allure.id("CIS-FUN-08")
@allure.title("🗑️ Корректная работа кнопки CLEAR ALL")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_archive_clear_all(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Отсканировать еще одну планету.
    4. Нажать кнопку "CLEAR ALL".
    5. В модальном окне нажать кнопку "Clear All".
    6. Проверить: архив очищен и не содержит записей.
    7. Проверить: текст в зоне архива.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.TRAPPIST_1F_NAME, data.TRAPPIST_1G_NAME])

    # ⚡ ACT
    cis.click_clear_all()
    cis.click_confirm_delete(clear_all_modal=True)

    # ✅ ASSERT
    cis.verify_planet_in_archive(
        [
            data.TRAPPIST_1F_NAME,
            data.TRAPPIST_1G_NAME,
        ],
        should_exist=False,
    )
    cis.verify_text(cis.archive_list, data.CIS_NO_SCAN_ARCHIVE)


@allure.id("CIS-FUN-09")
@allure.title("❌ Закрытие модалки 'Добавление планеты'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_сlose_add_planet_modal_via_all_triggers(cis):
    """
    Сценарий:
    1. Нажать кнопку "ADD PLANET".
    2. В модальном окне нажать кнопку "Close" (крестик).
    3. Проверить: модальное окно закрылось.
    4. Нажать кнопку "ADD PLANET".
    5. В модальном окне нажать кнопку "Cancel".
    6. Проверить: модальное окно закрылось.
    """

    # ⚡ ACT 1:
    cis.click_add_planet()
    cis.close_add_planet_modal(click_cross=True)

    # ✅ ASSERT 1:
    cis.verify_element_visibility(cis.planet_selector_modal, "hidden")

    # ⚡ ACT 2:
    cis.click_add_planet()
    cis.close_add_planet_modal(click_cancel=True)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.planet_selector_modal, "hidden")


@allure.id("CIS-FUN-10")
@allure.title("❌ Закрытие модалки 'Индекс инфо'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_сlose_index_info_modal_via_all_triggers(cis):
    """
    Сценарий:
    1. Нажать кнопку "INDEX INFO".
    2. В модальном окне нажать кнопку "Close" (крестик).
    3. Проверить: модальное окно закрылось.
    4. Нажать кнопку "INDEX INFO".
    5. В модальном окне нажать кнопку "Cancel".
    6. Проверить: модальное окно закрылось.
    """

    # ⚡ ACT 1:
    cis.click_index_info()
    cis.close_index_info_modal(click_cross=True)

    # ✅ ASSERT 1:
    cis.verify_element_visibility(cis.scan_info_modal, "hidden")

    # ⚡ ACT 2:
    cis.click_index_info()
    cis.close_index_info_modal(click_cancel=True)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.scan_info_modal, "hidden")


@allure.id("CIS-FUN-11")
@allure.title("❌ Закрытие модалки 'Подтверждения удаления'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_сlose_confirm_delete_modal_via_all_triggers(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Нажать кнопку "CLEAR ALL".
    4. В модальном окне нажать кнопку "Close" (крестик).
    5. Проверить: модальное окно закрылось.
    6. Нажать кнопку "CLEAR ALL".
    7. В модальном окне нажать кнопку "Cancel".
    8. Проверить: модальное окно закрылось.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.MARS_NAME])

    # ⚡ ACT 1:
    cis.click_clear_all()
    cis.close_delete_confirmation_modal(click_cross=True)

    # ✅ ASSERT 1:
    cis.verify_element_visibility(cis.delete_confirm_clear_all_modal, "hidden")

    # ⚡ ACT 2:
    cis.click_clear_all()
    cis.close_delete_confirmation_modal(click_cancel=True)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.delete_confirm_clear_all_modal, "hidden")


@allure.id("CIS-FUN-12")
@allure.title("❌ Закрытие модалки 'Детали'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_сlose_details_modal_via_all_triggers(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. В архиве нажать кнопку "DETAILS" у записи сканированной планеты.
    4. В модальном окне нажать кнопку "Close" (крестик).
    5. Проверить: модальное окно закрылось.
    6. В архиве нажать кнопку "DETAILS" у записи выбраной планеты.
    7. В модальном окне нажать кнопку "Cancel".
    8. Проверить: модальное окно закрылось.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.TAU_CETI_F_NAME])

    # ⚡ ACT 1:
    cis.click_details_for_planet(data.TAU_CETI_F_NAME)
    cis.close_details_modal(click_cross=True)

    # ✅ ASSERT 1:
    cis.verify_element_visibility(cis.details_modal, "hidden")

    # ⚡ ACT 2:
    cis.click_details_for_planet(data.TAU_CETI_F_NAME)
    cis.close_details_modal(click_cancel=True)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.details_modal, "hidden")


@allure.id("CIS-FUN-13")
@allure.title("❌ Закрытие модалки 'CIS Formula'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.functional
def test_close_cis_formula_modal(cis):
    """
    Сценарий:
    1. Нажать кнопку "CIS FORMULA".
    2. В модальном окне нажать кнопку "Close" (крестик).
    3. Проверить: модальное окно закрылось.
    4. Нажать кнопку "CIS FORMULA".
    5. В модальном окне нажать кнопку "Cancel".
    6. Проверить: модальное окно закрылось.
    """

    # ⚡ ACT 1:
    cis.click_cis_formula()
    cis.close_cis_formula_modal(click_cross=True)

    # ✅ ASSERT 1:
    cis.verify_element_visibility(cis.cis_formula_modal, "hidden")

    # ⚡ ACT 2%
    cis.click_cis_formula()
    cis.close_cis_formula_modal(click_cancel=True)

    # ✅ ASSERT 2:
    cis.verify_element_visibility(cis.cis_formula_modal, "hidden")
