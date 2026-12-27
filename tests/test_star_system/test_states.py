import allure
import pytest

from pages.star_system import StarSystemPage
from tests import data


@allure.id("CAS-01")
@allure.title("🌌 Валидация заголовка звездной системы")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "star-system")
@pytest.mark.regress
@pytest.mark.open_star_system
@pytest.mark.states
def test_open_star_system_title_validation(open_star_system):
    """
    Сценарий:
    1. Перейти на страницу 'star-system.html?star=trappist-1'.
    2. Проверить текст заголовка 'STAR SYSTEM TRAPPIST-1'.
    """

    # ⚡ ACT
    star: StarSystemPage = open_star_system("trappist-1")

    # ✅ ASSERT
    star.verify_text(
        star.star_system_title,
        data.STAR_SYSTEM_TRAPPIST_TITLE,
    )


@allure.id("CAS-02")
@allure.title("🌌 Валидация строки телеметрии")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "star-system")
@pytest.mark.regress
@pytest.mark.open_star_system
@pytest.mark.states
def test_telemetry_string_validation(open_star_system):
    """
    Сценарий:
    1. Перейти на страницу 'star-system.html?star=sun'.
    2. Проверить текст телеметрии "AURORA, SCANNING SOL (SUN) SYSTEM... 6 PLANETS DETECTED. AWAITING SELECTION.".
    """
    # ⚡ ACT
    star: StarSystemPage = open_star_system("sun")

    # ✅ ASSERT
    star.verify_text(
        star.system_telemetry, data.GREEN_TELEMETRY_SELECT_STAR_SYSTEM_SOL_AURORA
    )
