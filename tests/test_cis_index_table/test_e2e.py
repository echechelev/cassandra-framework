import allure
import pytest

from tests import data


@allure.id("CIS-E2E-01")
@allure.title("📥 Полный успешный цикл сканирования и добавления в архив")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_full_scan_to_archive(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать на кнопку "ANALYZE CIS" и дождаться окончания сканирования.
    3. Проверить: запись появилась в зоне архива.
    4. Проверить: кнопка "ANALYZE CIS" неактивна.
    5. Проверить текст и цвет телеметрии.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.TEEGARDEN_B_NAME])

    # ✅ ASSERT
    cis.verify_planet_in_archive(
        data.TEEGARDEN_B_NAME,
        should_exist=True,
    )
    cis.verify_element_state(cis.analyze_cis_btn, "disabled")
    cis.verify_telemetry_message_color(green=True)
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TEEGARDEN_B,
    )


@allure.id("CIS-E2E-02")
@allure.title("🔄 Повторное сканирование планеты после её удаления из архива")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_rescanning_after_archive_removal(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать на кнопку "ANALYZE CIS" и дождаться окончания сканирования.
    3. Нажать на кнопку "DELETE" в архиве на записи планеты.
    4. Нажать на кнопку "DELETE" в модальном окне удаления.
    5. Проверить: планета удалилась из архива.
    6. Проверить: текст пустой зоны сканера.
    7. Проверить: текст пустой зоны архива.
    8. Проверить: кнопка "ANALYZE CIS" заблокирована.
    9. Повторно добавить и отсканировать ту же планету.
    10. Проверить: запись снова добавлена в архив.
    11. Проверить: кнопка "ANALYZE CIS" заблокирована.
    """

    # ⚡ ACT 1:
    cis.add_and_scan_planets([data.MARS_NAME])
    cis.click_delete_for_planet(data.MARS_NAME)
    cis.click_confirm_delete(delete_modal=True)

    # ✅ ASSERT 1:
    cis.verify_planet_in_archive(data.MARS_NAME, should_exist=False)
    cis.verify_text(
        {
            cis.scanner_empty: data.CIS_TEXT_DEEP_SCAN_READY,
            cis.archive_list: data.CIS_NO_SCAN_ARCHIVE,
        }
    )
    cis.verify_element_state(cis.analyze_cis_btn, "disabled")

    # ⚡ ACT 2:
    cis.add_and_scan_planets([data.MARS_NAME])

    # ✅ ASSERT 2:
    cis.verify_planet_in_archive(data.MARS_NAME)
    cis.verify_element_state(cis.analyze_cis_btn, "disabled")


@allure.id("CIS-E2E-03")
@allure.title("⏹️ Сценарий замены выбранной планеты без сканирования")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_change_target_planet_without_scanning(cis):
    """
    Сценарий:
    1. Нажать кнопку "Add planet".
    2. Выбрать планету для сканирования.
    3. Снова нажать кнопку "Add planet".
    4. Выбрать другую планету для сканирования.
    5. Проверить: в заголовке зоны сканирования отображается имя второй планеты.
    6. Проверить: текст зоны архива.
    7. Проверить текст и цвет телеметрии.
    """

    # ⚡ ACT
    cis.click_add_planet()
    cis.select_planet(data.MERCURY_NAME)
    cis.click_add_planet()
    cis.select_planet(data.VENUS_NAME)

    # ✅ ASSERT
    cis.verify_telemetry_message_color(green=True)
    cis.verify_text(
        {
            cis.scan_planet_name: data.VENUS_NAME,
            cis.archive_list: data.CIS_NO_SCAN_ARCHIVE,
            cis.system_telemetry: data.GREEN_TELEMETRY_CIS_TARGET_VENUS,
        }
    )



@allure.id("CIS-E2E-04")
@allure.title("🔄 Восстановление состояния сканера после перезагрузки страницы (F5)")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_state_persistence_on_f5(cis):
    """
    Сценарий:
    1. Перейти на страницу "cis-index-table.html".
    2. Нажать кнопку "Add planet".
    3. Выбрать планету для сканирования.
    4. Нажать на кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    5. Обновить страницу (F5).
    6. Проверить: имя планеты в заголовке зоны сканирования.
    7. Проверить: итоговый % CIS.
    8. Проверить: запись в архиве.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.MERCURY_NAME])

    # ⚡ ACT
    cis.click_refresh_page()

    # ✅ ASSERT
    cis.verify_text(cis.scan_planet_name, data.MERCURY_NAME)
    cis.validate_complete_cis_calculation(expected_score="19.8%")
    cis.verify_planet_in_archive(data.MERCURY_NAME)


@allure.id("CIS-E2E-05")
@allure.title("⏪ Восстановление сканера после кнопки 'Назад'")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_scanner_state_restored_after_back_button(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать на кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Нажать кнопку "Назад" в браузере.
    4. Нажать на кнопку "CIS INDEX TABLE" для возврата на страницу.
    5. Проверить: имя планеты в заголовке зоны сканирования.
    6. Проверить: итоговый % CIS.
    7. Проверить: запись в архиве содержит имя планеты.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.MARS_NAME])

    # ⚡ ACT
    cis.click_browser_back()
    cis.click_cis_index_table()

    # ✅ ASSERT
    cis.verify_text(cis.scan_planet_name, data.MARS_NAME)
    cis.validate_complete_cis_calculation(expected_score="44.0%")
    cis.verify_planet_in_archive(data.MARS_NAME)


@allure.id("CIS-E2E-06")
@allure.title("🧭 Восстановление сканера после перехода на Дашборд")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_scanner_state_restored_after_dashboard_visit(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Нажать кнопку "DASHBOARD".
    4. Нажать кнопку "CIS INDEX TABLE" для возврата на страницу.
    5. Проверить: имя планеты в заголовке зоны сканера.
    6. Проверить: итоговый % CIS.
    7. Проверить: запись об отсканированной планете присутствует в архиве.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.NEPTUNE_NAME])

    # ⚡ ACT
    cis.click_dashboard()
    cis.click_cis_index_table()

    # ✅ ASSERT
    cis.verify_text(cis.scan_planet_name, data.NEPTUNE_NAME)
    cis.validate_complete_cis_calculation(expected_score="37.3%")
    cis.verify_planet_in_archive(data.NEPTUNE_NAME)


@allure.id("CIS-E2E-07")
@allure.title("💾 Сохранение сортировки CIS при перезагрузке и навигации")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.e2e
def test_sort_persistence_during_navigation(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Отсканировать еще 2 планеты (повторить шаги 1-2).
    4. Обновить страницу (F5).
    5. Проверить: результаты в архиве отсортированы по убыванию % CIS.
    6. Нажать кнопку "Назад" в браузере.
    7. Нажать кнопку "CIS INDEX TABLE" для возврата.
    8. Проверить: сортировка результатов по убыванию % CIS сохранена.
    9. Нажать кнопку "DASHBOARD".
    10. Нажать кнопку "CIS INDEX TABLE" для возврата.
    11. Проверить: сортировка результатов по убыванию % CIS сохранена.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.MERCURY_NAME, data.VENUS_NAME, data.MARS_NAME])

    # ⚡ ACT 1:
    cis.click_refresh_page()

    # ✅ ASSERT 1:
    cis.verify_archive_sorted_by_score_descending()

    # ⚡ ACT 2:
    cis.click_browser_back()
    cis.click_cis_index_table()

    # ✅ ASSERT 2:
    cis.verify_archive_sorted_by_score_descending()

    # ⚡ ACT 3:
    cis.click_dashboard()
    cis.click_cis_index_table()

    # ✅ ASSERT 3:
    cis.verify_archive_sorted_by_score_descending()
