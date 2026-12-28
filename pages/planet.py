import allure
from selene import be, browser, have

from pages.core import CorePage


class PlanetPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # Имя планеты
    planet_name_element = browser.element(".planet-name")

    # Левая панель (Технические данные)
    mass_planet = browser.element('[data-wm-id="tech-mass"]')

    # Правая панель (Профиль планты/Статусс разведки)
    mission_status = browser.element('[data-wm-id="mission-status-text"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================
    @allure.step("Открытие страницы Star Info")
    def open(self, url_path: str, expect_redirect: bool = False):
        """Открывает страницу Planet через переданный URL.

        Args:
            url_path: Путь к странице.
            expect_redirect: Если True, не ждет отрисовки tech-panel.
        """

        browser.open(url_path)

        if not expect_redirect:
            self.tech_panel.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка имени планеты")
    def check_planet_name(self, expected_name: str):
        """Проверяет, что на странице отображается корректное имя планеты.

        Args:
            expected_name: Ожидаемое имя планеты.
        """
        with allure.step(f"Проверяем, что имя планеты равно '{expected_name}'"):
            browser.element(".planet-name").should(have.text(expected_name))

        return self

    @allure.step("Проверка массы планеты")
    def verify_tech_mass(self, expected_text: str):
        """Проверяет значение массы планеты в левой панели метрик."""
        with allure.step(f"Проверка массы (левая панель): '{expected_text}'"):
            self.mass_planet.should(have.text(expected_text))

        return self

    @allure.step("Проверка описания планеты")
    def verify_info_description(self, expected_text: str):
        """Проверяет текст описания планеты в правой панели профиля."""
        with allure.step(f"Проверка описания (правая панель): '{expected_text}'"):
            self.info_description.should(have.text(expected_text))

        return self

    @allure.step("Проверка статуса миссии")
    def verify_mission_status(self, expected_text: str):
        """Проверяет текст статуса разведки в правой панели."""
        with allure.step(f"Проверка статуса миссии (правая панель): '{expected_text}'"):
            self.mission_status.should(have.text(expected_text))

        return self

    # endregion
