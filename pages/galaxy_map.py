import allure
from selene import be, browser

from pages.core import CorePage
from tests import data


class GalaxyMapPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # URL
    PATH = data.GALAXY_MAP_URL

    # Кнопки звезды
    black_hole_btn = browser.element('[data-wm-id="black-hole-btn"]')
    sun_btn = browser.element('[data-wm-id="star-sun-btn"]')
    alpha_centauri_btn = browser.element('[data-wm-id="star-alpha-centauri-a-btn"]')
    epsilon_eridani_btn = browser.element('[data-wm-id="star-epsilon-eridani-btn"]')
    tau_ceti_btn = browser.element('[data-wm-id="star-tau-ceti-btn"]')
    teegarden_btn = browser.element('[data-wm-id="star-teegarden-btn"]')
    trappist_1_btn = browser.element('[data-wm-id="star-trappist-1-btn"]')

    # Заголовки
    galaxy_title = browser.element('[data-wm-id="galaxy-title"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================
    @allure.step("Открытие страницы карты галактик")
    def open(self):
        """Открывает страницу карты галактик и проверяет её загрузку."""
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.GALAXY_MAP_URL)
            self.dashboard_btn.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ 🖱️ ДЕЙСТВИЯ С КНОПКАМИ
    # ========================================================================
    @allure.step("Клик по кнопке звезды")
    def click_star_button(self, star_key: str):
        """Кликает по кнопке звезды и ожидает перехода на страницу звёздной системы."""
        with allure.step(f"Клик по кнопке звезды: {star_key}"):
            star_btn = browser.element(f"[data-wm-id='star-{star_key}-btn']")
            self._click(star_btn, f"Звезда {star_key}")
            self.wait_for_url(f"star-system.html?star={star_key}")

        return self

    @allure.step("Нажатие на черную дыру")
    def click_black_hole(self):
        """Нажимает на черную дыру."""
        with allure.step("Кликаем по черной дыре"):
            self._click(self.black_hole_btn, "Черная дыра")

        return self

    @allure.step("Клик по звёздной системе")
    def click_star(self, element):
        """Универсальный клик по любой звезде."""
        self._click(element, "Звезда")
        
        return self

    @allure.step("Клик по звезде по ключу")
    def click_star_by_key(self, star_key: str):
        """Кликает по кнопке звезды по её ключу (sun, tau-ceti, ...)."""
        self.click_star(browser.element(f"[data-wm-id='star-{star_key}-btn']"))

        return self

    # endregion
