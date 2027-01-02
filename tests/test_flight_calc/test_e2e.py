import allure
import pytest

from tests import data


@allure.id("FC-E2E-01")
@allure.title("🚀 Полный цикл расчета времени полета внутри системы на Voyager")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "flight-calc")
@pytest.mark.flight_calc
@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.e2e
def test_intra_system_voyager_flight_calculation(flight):
    """
    Сценарий:
    1. Выбрать систему и планету в секции отправления (Dep System / Dep Planet).
    2. Выбрать систему и планету в секции прибытия (Arr System / Arr Planet).
    3. Выбрать тип корабля "Voyager (16 km/s)".
    4. Нажать кнопку "Start".
    5. Проверить: в выдаче появляется корректное значение расчетов.
    """

    # 🎬 ARRANGE
    flight.fill_systems_and_planets(
        dep_system=data.SOL_CALC_ID_SYSTEM,
        dep_planet=data.EARTH_CALC_SELECT,
        arr_system=data.SOL_CALC_ID_SYSTEM,
        arr_planet=data.MARS_CALC_SELECT,
    )
    flight.select_ship(voyager=True)

    # ⚡ ACT
    flight.click_start_calc()

    # ✅ ASSERT
    flight.verify_flight_time(years=0, months=6, days=26)
