import allure
from selene import be, browser, have
from selenium.common.exceptions import (
    TimeoutException,
)
from selenium.webdriver.common.by import By

from pages.core import CorePage
from tests import data


class MissionControlPage(CorePage):

    # URL
    PATH = data.MISSION_CONTROL_URL

    # Экран приветствия
    plan_mission_btn = browser.element('[data-wm-id="mc-plan-mission-btn"]')

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("🌐 Открытие страницы контроля миссий")
    def open(self):
        """Открывает страницу контроля миссий и проверяет её загрузку.

        Returns:
            self: Экземпляр Mission control page для chaining-а методов.

        Raises:
            AssertionError: Если страница не загрузилась в течение таймаута.
        """
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            try:
                self.wait_for_url(expected_url_part=data.MISSION_CONTROL_URL)

                self.plan_mission_btn.should(be.visible)

            except TimeoutException:
                raise AssertionError(
                    "❌ Mission control page did not load!\n"
                    f"   Expected URL: {self.PATH}\n"
                    f"   Actual URL: {browser.driver.current_url}\n"
                    "   Timeout: plan_mission_btn did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while opening mission control page!\n"
                    f"   Path: {self.PATH}\n"
                    f"   Error: {e}"
                ) from e
        return self

    # endregion
