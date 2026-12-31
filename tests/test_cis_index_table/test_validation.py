import allure
import pytest

from tests import data


@allure.id("CIS-VAL-01")
@allure.title("🌍 Расчет CIS: Земля (Эталон)")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.validation
def test_cis_calculation_earth_reference(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: цвет текста статуса и значения % CIS соответствуют зоне пригодности.
    4. Проверить: итоговый % оценки планеты CIS соответствует эталону.
    5. Проверить: текстовый статус пригодности соответствует эталону.
    6. Проверить: все детальные показатели сканирования заполнены и соответствуют эталону.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.EARTH_NAME])

    # ✅ ASSERT
    cis.verify_element_color(
        {
            cis.cis_score: "green",
            cis.cis_status: "green",
        },
        check_color=True,
    )
    cis.validate_complete_cis_calculation(
        expected_score="100.0%",
        expected_status="HIGHLY HABITABLE",
        expected_params={
            "HABITABLE ZONE": "100",
            "HYDROSPHERE": "100",
            "BREATHABILITY": "100",
            "GRAVITY": "100",
            "STAR RADIATION": "65",
            "SURFACE": "100",
            "ATMOSPHERE": "100",
            "CLIMATE": "100",
            "MAGNETIC": "100",
        },
    )


@allure.id("CIS-VAL-02")
@allure.title("🟢 Расчет CIS зеленая зона")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_cis_calculation_green_zone(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: цвет текста статуса и значения % CIS соответствуют зоне пригодности.
    4. Проверить: итоговый % оценки планеты CIS соответствует эталону.
    5. Проверить: текстовый статус пригодности соответствует эталону.
    6. Проверить: все детальные показатели сканирования заполнены и соответствуют эталону.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.TRAPPIST_1E_NAME])

    # ✅ ASSERT
    cis.verify_element_color(
        {
            cis.cis_score: "green",
            cis.cis_status: "green",
        },
        check_color=True,
    )
    cis.validate_complete_cis_calculation(
        expected_score="77.0%",
        expected_status="HIGHLY HABITABLE",
        expected_params={
            "HABITABLE ZONE": "85",
            "HYDROSPHERE": "80",
            "BREATHABILITY": "10",
            "GRAVITY": "90",
            "STAR RADIATION": "40",
            "SURFACE": "95",
            "ATMOSPHERE": "70",
            "CLIMATE": "60",
            "MAGNETIC": "60",
        },
    )


@allure.id("CIS-VAL-03")
@allure.title("🟡 Расчет CIS желтая зона")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_cis_calculation_yellow_zone(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: цвет текста статуса и значения % CIS соответствуют зоне пригодности.
    4. Проверить: итоговый % оценки планеты CIS соответствует эталону.
    5. Проверить: текстовый статус пригодности соответствует эталону.
    6. Проверить: все детальные показатели сканирования заполнены и соответствуют эталону.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.TRAPPIST_1F_NAME])

    # ✅ ASSERT
    cis.verify_element_color(
        {
            cis.cis_score: "yellow",
            cis.cis_status: "yellow",
        },
        check_color=True,
    )
    cis.validate_complete_cis_calculation(
        expected_score="70.5%",
        expected_status="CONDITIONALLY HABITABLE",
        expected_params={
            "HABITABLE ZONE": "80",
            "HYDROSPHERE": "70",
            "BREATHABILITY": "5",
            "GRAVITY": "95",
            "STAR RADIATION": "35",
            "SURFACE": "90",
            "ATMOSPHERE": "60",
            "CLIMATE": "50",
            "MAGNETIC": "50",
        },
    )


@allure.id("CIS-VAL-04")
@allure.title("🔴 Расчет CIS красная зона")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_cis_calculation_red_zone(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: цвет текста статуса и значения % CIS соответствуют зоне пригодности.
    4. Проверить: итоговый % оценки планеты CIS соответствует эталону.
    5. Проверить: текстовый статус пригодности соответствует эталону.
    6. Проверить: все детальные показатели сканирования заполнены и соответствуют эталону.
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.PROXIMA_B_NAME])

    # ✅ ASSERT
    cis.verify_element_color(
        {
            cis.cis_score: "red",
            cis.cis_status: "red",
        },
        check_color=True,
    )
    cis.validate_complete_cis_calculation(
        expected_score="50.6%",
        expected_status="MARGINALLY HABITABLE",
        expected_params={
            "HABITABLE ZONE": "75",
            "HYDROSPHERE": "40",
            "BREATHABILITY": "0",
            "GRAVITY": "95",
            "STAR RADIATION": "85",
            "SURFACE": "100",
            "ATMOSPHERE": "30",
            "CLIMATE": "35",
            "MAGNETIC": "20",
        },
    )


@allure.id("CIS-VAL-05")
@allure.title("⚪ Расчет CIS серая зона")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_cis_calculation_gray_zone(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: цвет текста статуса и значения % CIS соответствуют зоне пригодности.
    4. Проверить: итоговый % оценки планеты CIS соответствует эталону.
    5. Проверить: текстовый статус пригодности соответствует эталону.
    6. Проверить: все детальные показатели сканирования заполнены и соответствуют эталону.
    """

    # Проверка граничного значения.
    # CIS PROXIMA_C = 39.4%.
    # Граничный диапзон в window.CIS_THRESHOLDS.
    # min: 0 "UNINHABITABLE" и min: 40, label: "MARGINALLY HABITABLE".

    # ⚡ ACT
    cis.add_and_scan_planets([data.PROXIMA_C_NAME])

    # ✅ ASSERT
    cis.verify_element_color(
        {
            cis.cis_score: "gray",
            cis.cis_status: "gray",
        },
        check_color=True,
    )
    cis.validate_complete_cis_calculation(
        expected_score="39.4%",
        expected_status="UNINHABITABLE",
        expected_params={
            "HABITABLE ZONE": "20",
            "HYDROSPHERE": "60",
            "BREATHABILITY": "0",
            "GRAVITY": "60",
            "STAR RADIATION": "45",
            "SURFACE": "30",
            "ATMOSPHERE": "50",
            "CLIMATE": "10",
            "MAGNETIC": "30",
        },
    )


@allure.id("CIS-VAL-06")
@allure.title("🔒 Блокировка интерфейса во время анимации сканирования")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_ui_blocked_during_scan(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS", не дожидаясь завершения сканирования.
    3. Проверить: кнопки "ADD PLANET", "ANALYZE CIS", "CLEAR ALL" и "INDEX INFO" заблокированы (disabled).
    """

    # ⚡ ACT
    cis.click_add_planet()
    cis.select_planet(data.EPSILON_ERIDANI_C_NAME)
    cis.click_analyze_cis(wait_for_completion=False)

    # ✅ ASSERT
    cis.verify_element_state(
        {
            cis.add_planet_btn: "disabled",
            cis.analyze_cis_btn: "disabled",
            cis.clear_all_btn: "disabled",
            cis.index_info_btn: "disabled",
        }
    )


@allure.id("CIS-VAL-07")
@allure.title("🎨 Проверка цветовой кодировки параметров")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_color_coding(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Проверить: параметр "SURFACE" отображается зеленым цветом (rgb(46, 204, 113)).
    4. Проверить: параметр "HABITABLE ZONE" отображается желтым цветом (rgb(241, 196, 15)).
    5. Проверить: параметр "ATMOSPHERE" отображается красным цветом (rgb(231, 76, 60)).
    6. Проверить: параметр "CLIMATE" отображается серым цветом (rgb(127, 140, 141)).
    7. Проверить: параметр "STAR RADIATION" отображается желто-черной полосатой индикацией (базовый цвет rgb(241, 196, 15)).
    """

    # ⚡ ACT
    cis.add_and_scan_planets([data.TAU_CETI_H_NAME])

    # ✅ ASSERT
    cis.verify_param_bar_color(
        {
            "SURFACE": "rgb(46, 204, 113)",
            "HABITABLE ZONE": "rgb(241, 196, 15)",
            "ATMOSPHERE": "rgb(231, 76, 60)",
            "CLIMATE": "rgb(127, 140, 141)",
        }
    )
    cis.verify_param_bar_is_striped("STAR RADIATION", "rgb(241, 196, 15)")


@allure.id("CIS-VAL-08")
@allure.title("📡 Проверка обновления строки телеметрии во время сканирования")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_verify_telemetry_updates_during_scanning_process(cis):
    """
    Сценарий:
    1. Оценить начальное состояние телеметрии.
    2. Проверить: текст и цвет телеметрии.
    3. Выбрать планету для сканирования.
    4. Проверить: текст и цвет телеметрии.
    6. Нажать на кнопку "Analyze cis" и дождаться результатов сканирования.
    7. Проверить: текст и цвет телеметрии.
    """

    # ✅ ASSERT 1:
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_READY_TO_BEGIN,
    )
    cis.verify_telemetry_message_color(green=True)

    # ⚡ ACT 1:
    cis.click_add_planet()
    cis.select_planet(data.TRAPPIST_1H_NAME)

    # ✅ ASSERT 2:
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_TARGET_TRAPPIST_1H,
    )
    cis.verify_telemetry_message_color(green=True)

    # ⚡ ACT 2:
    cis.click_analyze_cis()

    # ✅ ASSERT 3:
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TRAPPIST_1H,
    )
    cis.verify_telemetry_message_color(green=True)


@allure.id("CIS-VAL-09")
@allure.title("📡 Проверка обновления строки телеметрии после удаления")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "cis-index-table")
@pytest.mark.cis_index_table
@pytest.mark.regress
@pytest.mark.validation
def test_verify_telemetry_updates_after_deletion_process(cis):
    """
    Сценарий:
    1. Выбрать планету для сканирования.
    2. Нажать кнопку "ANALYZE CIS" и дождаться завершения сканирования.
    3. Нажать кнопку "CLEAR ALL".
    4. В модальном окне нажать кнопку "Clear All".
    5. Проверить: текст и цвет телеметрии.
    6. Выбрать и отсканировать вторую планету.
    7. В архиве нажать кнопку "DELETE" у записи второй планеты.
    8. В модальном окне нажать кнопку "DELETE".
    9. Проверить: текст и цвет телеметрии.
    """

    # 🎬 ARRANGE
    cis.add_and_scan_planets([data.TRAPPIST_1H_NAME])

    # ⚡ ACT 1:
    cis.click_clear_all()
    cis.click_confirm_delete(clear_all_modal=True)

    # ✅ ASSERT 1:
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_ARCHIVE_CLEARED,
    )
    cis.verify_telemetry_message_color(green=True)

    # ⚡ ACT 2:
    cis.add_and_scan_planets([data.TRAPPIST_1H_NAME])
    cis.click_delete_for_planet(data.TRAPPIST_1H_NAME)
    cis.click_confirm_delete(delete_modal=True)

    # ✅ ASSERT 2:
    cis.verify_text(
        cis.system_telemetry,
        data.GREEN_TELEMETRY_CIS_SCAN_RECORD_DELETED_TRAPPIST_1H,
    )
    cis.verify_telemetry_message_color(green=True)

