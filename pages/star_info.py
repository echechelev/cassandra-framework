import allure
from selene import be, browser, have

from pages.core import CorePage


class StarInfoPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # Левая панель (Технические данные / Tech Panel)
    tech_panel_type = browser.element('[data-wm-id="tech-panel-type"]')
    tech_panel_name = browser.element('[data-wm-id="tech-panel-name"]')
    tech_classification = browser.element('[data-wm-id="tech-classification"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================
    @allure.step("Открытие страницы Star Info")
    def open(self, url_path: str, expect_redirect: bool = False):
        """Открывает страницу Star Info через переданный URL.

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
    @allure.step("Проверка отрисовки визуала")
    def verify_visual_class(self, expected_class: str):
        """Проверяет отрисовку визуала объекта."""
        selector = '.black-hole' if expected_class == 'black-hole' else f'.star-sphere.{expected_class}'
        browser.element(selector).should(be.visible)

        return self

    @allure.step("Проверка классификации звезды")
    def verify_tech_classification(self, expected_text: str):
        """Проверяет текст классификации в левой технической панели."""
        self.tech_classification.should(have.text(expected_text))

        return self

    @allure.step("Проверка описания звезды")
    def verify_info_description(self, expected_text: str):
        """Проверяет начало описания в правой информационной панели."""
        self.info_description.should(have.text(expected_text))
    
        return self
    
    #endregion
    

