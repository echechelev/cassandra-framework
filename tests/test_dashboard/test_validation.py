import allure
import pytest

from tests import data


@allure.id("DASH-VAL-01")
@allure.title("📡 Валидация контента 404-заглушки")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "dashboard")
@pytest.mark.dashboard
@pytest.mark.regress
@pytest.mark.validation
def test_validation_of_the_404_placeholder_content(aurora):
    """
    Сценарий:
    1. Нажать кнопку "Uplink" и пропустить загрузку прогресс-бара.
    2. Нажать на кнопку "Cassandra Settings".
    3. Проверить: отображается код ошибки.
    4. Проверить: отображается информационное сообщение.
    5. Проверить: текст телеметрии.
    """

    # 🎬 ARRANGE
    aurora.click_uplink()
    aurora.fast_forward_uplink()

    # ⚡ ACT
    aurora.click_settings()

    # ✅ ASSERT
    aurora.verify_text(
        {
            aurora.settings_error_code: data.ERROR_404,
            aurora.settings_error_desc: data.TEXT_SETTINGS,
            aurora.settings_terminal: data.RED_TELEMETRY_MODULE_NOT_FOUND,
        }
    )
