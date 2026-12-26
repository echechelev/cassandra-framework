import json
import logging
import re
import time
from typing import Any

logger = logging.getLogger(__name__)

import allure
from selene import be, browser, have, query
from selene.core.entity import Element
from selene.core.exceptions import ConditionNotMatchedError
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 0️⃣ 1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣ 8️⃣ 9️⃣


class CorePage:
    """Общие методы и локаторы."""

    # Общие кнопки дашборда и угловые кнопки навигации
    galaxy_map_btn = browser.element('[data-wm-id="nav-galaxy-map-btn"]')
    flight_calc_btn = browser.element('[data-wm-id="nav-flight-calc-btn"]')
    cis_index_table_btn = browser.element('[data-wm-id="nav-cis-index-table-btn"]')
    mission_control_btn = browser.element('[data-wm-id="nav-mission-control-btn"]')
    cassandra_settings_btn = browser.element('[data-wm-id="nav-cassandra-settings-btn"]')

    # Угловые кнопки навигации
    log_in_btn = browser.element('[data-wm-id="nav-login-btn"]')
    sign_up_btn = browser.element('[data-wm-id="nav-signup-btn"]')
    restore_btn = browser.element('[data-wm-id="nav-restore-btn"]')
    dashboard_btn = browser.element('[data-wm-id="nav-dashboard-btn"]')
    star_system_btn = browser.element('[data-wm-id="nav-star-system-btn"]')

    # Служебные элементы 
    system_telemetry = browser.element('[data-wm-id="system-telemetry"]')

    # ========================================================================
    # region 1️⃣ 🧭 Навигация
    # ========================================================================

    @allure.step("Открытие страницы")
    def open_url(self, url: str):
        """Открывает переданный URL в браузере."""
        with allure.step(f"URL: {url}"):
            try:
                browser.open(url)
            except Exception as e:
                raise AssertionError(
                    f"❌ Не удалось открыть страницу!\n"
                    f"   Ожидаемый URL: {url}\n"
                    f"   Ошибка браузера: {e}"
                ) from e
        return self

    @allure.step("Ожидание перехода на URL")
    def wait_for_url(
        self, 
        expected_url_part: str, 
        element_to_wait: Element | None = None, 
        timeout: float = 10.0
    ):
        """
        Ждет появления элемента (если передан) и перехода на URL, содержащий ожидаемую часть.
    
        Args:
            expected_url_part: Ожидаемая часть URL.
            element_to_wait: Selene-элемент для ожидания появления (по умолчанию None).
            timeout: Таймаут ожидания в секундах (по умолчанию 10.0).
        """
        try:
            if element_to_wait is not None:
                with allure.step("Ожидаем появление элемента"):
                    element_to_wait.should(be.visible)

            with allure.step(f"Ожидаем URL, содержащий: '{expected_url_part}'"):
                WebDriverWait(browser.driver, timeout).until(EC.url_contains(expected_url_part))

        except TimeoutException:
            if element_to_wait is not None:
                raise AssertionError(
                    f"❌ Element did not appear within {timeout} seconds!\n"
                    f"   Expected URL part: {expected_url_part}\n"
                    f"   Condition: Element must be visible before URL check"
                )
            else:
                raise AssertionError(
                    f"❌ URL did not contain '{expected_url_part}' within {timeout} seconds!\n"
                    f"   Current URL: {browser.driver.current_url}\n"
                    f"   Expected part: {expected_url_part}\n"
                    f"   Condition: Browser URL must contain the expected part"
                )
   
        return self

    @allure.step("Ожидание точного совпадения URL (строгая проверка)")
    def wait_for_url_strict(
        self, 
        expected_url: str, 
        element_to_wait: Element | None = None, 
        timeout: float = 10.0
    ):
    
        try:
            if element_to_wait is not None:
                with allure.step("Ожидаем появление элемента"):
                    element_to_wait.should(be.visible)

            with allure.step(f"Ожидаем URL, заканчивающийся на: '{expected_url}'"):
                WebDriverWait(browser.driver, timeout).until(
                    lambda driver: driver.current_url.endswith(expected_url)
                )

        except TimeoutException:
            current_url = browser.driver.current_url
            raise AssertionError(
                f"❌ URL mismatch within {timeout} seconds!\n"
                f"   Expected URL ending with: {expected_url}\n"
                f"   Current URL: {current_url}"
            )
   
        return self
    
    @allure.step("🚫 Открытие страницы без авторизации")
    def open_unauthenticated(self, url: str):
        """
        Открывает страницу с очищенным sessionStorage (для негативных тестов).
        Симулирует переход на страницу без авторизации.
        """
        with allure.step(f"Открываем страницу: {url}"):
            browser.open(url)

        with allure.step("Очищаем sessionStorage и обновляем страницу"):
            browser.driver.execute_script("sessionStorage.clear();")
            browser.driver.refresh()

        return self

    #endregion
    
    # ========================================================================
    # region 2️⃣ 🖱️ Методы для кнопок 
    # ========================================================================

    @allure.step("Нажатие кнопки Galaxy Map")
    def click_galaxy_map(self):
        """Нажимает кнопку карта галактики."""
        with allure.step("Кликаем по кнопке Galaxy Map"):
            try:
                self.galaxy_map_btn.should(be.visible).should(be.enabled)
                self.galaxy_map_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Galaxy Map button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Galaxy map!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Flight Calc")
    def click_flight_calc(self):
        """Нажимает кнопку Flight Calc."""
        with allure.step("Кликаем по кнопке Flight Calc"):
            try:
                self.flight_calc_btn.should(be.visible).should(be.enabled)
                self.flight_calc_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Flight Calc button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Flight Calc!\n"
                    f"   Error: {e}"
                ) from e
        return self 

    @allure.step("Нажатие кнопки CIS Index Table")
    def click_cis_index_table(self):
        """Нажимает кнопку перехода к CIS Index Table."""
        with allure.step("Кликаем по кнопке CIS Index Table"):
            try:
                self.cis_index_table_btn.should(be.visible).should(be.enabled)
                self.cis_index_table_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ CIS Index button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking CIS Index!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Mission Control")
    def click_mission_control(self):
        """Нажимает кнопку Mission Control."""
        with allure.step("Кликаем по кнопке Mission Control"):
            try:
                self.mission_control_btn.should(be.visible).should(be.enabled)
                self.mission_control_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Mission Control button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Mission Control!\n"
                    f"   Error: {e}"
                ) from e
        return self
    
    @allure.step("Нажатие кнопки Cassandra Settings")
    def click_cassandra_settings(self):
        """Нажимает кнопку Cassandra Settings."""
        with allure.step("Кликаем по кнопке Cassandra Settings"):
            try:
                self.cassandra_settings_btn.should(be.visible).should(be.enabled)
                self.cassandra_settings_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Cassandra Settings button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Cassandra Settings!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Log In")
    def click_log_in(self):
        """Нажимает кнопку входа в систему."""
        with allure.step("Кликаем по кнопке Log In"):
            try:
                self.log_in_btn.should(be.visible).should(be.enabled)
                self.log_in_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Log In button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Log In!\n"
                    f"   Error: {e}"
                ) from e
        return self
    
    @allure.step("Нажатие кнопки Sign Up")
    def click_sign_up(self):
        """Нажимает кнопку регистрации нового пользователя."""
        with allure.step("Кликаем по кнопке Sign Up"):
            try:
                self.sign_up_btn.should(be.visible).should(be.enabled)
                self.sign_up_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Sign Up button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Sign Up!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Restore")
    def click_restore(self):
        """Нажимает кнопку восстановления доступа."""
        with allure.step("Кликаем по кнопке Restore"):
            try:
                self.restore_btn.should(be.visible).should(be.enabled)
                self.restore_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Restore button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Restore!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Dashboard")
    def click_dashboard(self):
        """Нажимает кнопку перехода на Dashboard."""
        with allure.step("Кликаем по кнопке Dashboard"):
            try:
                self.dashboard_btn.should(be.visible).should(be.enabled)
                self.dashboard_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Dashboard button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Dashboard!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Нажатие кнопки Star-System")
    def click_star_system(self):
        """Нажимает кнопку звездная система."""
        with allure.step("Кликаем по кнопке Star System"):
            try:
                self.star_system_btn.should(be.visible).should(be.enabled)
                self.star_system_btn.click()
            except TimeoutException:
                raise AssertionError(
                    "❌ Star System button not found or not clickable!\n"
                    "   Timeout: button did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while clicking Restore!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Обновляем страницу браузера")
    def click_refresh_page(self):
        """
        Обновляет текущую страницу (аналог F5 или Ctrl+R).
        """
        try:
            browser.driver.refresh()
        except Exception as e:
            raise AssertionError("❌ Failed to refresh page!\n" f"   Error: {e}") from e
        return self

    @allure.step("Нажатие кнопки 'Назад' в браузере")
    def click_browser_back(self):
        """Нажимает кнопку 'Назад' в браузере для возврата на предыдущую страницу."""
        try:
            browser.driver.back()
        except Exception as e:
            raise AssertionError(
                f"❌ Unexpected error while clicking browser Back button!\n"
                f"   Error: {e}"
            ) from e
        return self

    @allure.step("Попытка клика по неактивной кнопке")
    def try_click_disabled_button(self, button_element):
        """
        Проверяет, что кнопка неактивна, и пытается по ней кликнуть.
        Если клик блокируется (ожидаемо) — тест идет дальше.
        Если клик всё же проходит (баг) — тест падает.
        """
        # Автоматически получаем описание элемента из его локатора Selene
        element_desc = str(button_element)

        with allure.step(f"Проверяем, что кнопка {element_desc} неактивна (disabled)"):
            button_element.should(be.disabled)

        with allure.step(f"Пытаемся кликнуть по кнопке {element_desc}"):
            try:
                button_element.click()
                
                raise AssertionError(
                    f"❌ Click on {element_desc} succeeded, although it should be disabled!\n"
                    f"   Bug: the button does not have the 'disabled' attribute or JS does not block the click."
                )
            except Exception as e:  # noqa: BLE001
                logger.info(f"Click on {element_desc} was blocked as expected: {e}")

        return self
   
    #endregion

    # ========================================================================
    # region 3️⃣ 💬 ТЕЛЕМЕТРИЯ И ТЕКСТЫ
    # ========================================================================
    @allure.step("Проверка содержимого элемента (текст или value)")
    def verify_text(
        self,
        element_or_dict: dict[Any, str] | Any,
        expected_text: str | None = None,
    ):
        """
        Универсальная проверка содержимого элемента.
        Автоматически определяет тип элемента:
        - Для <input> и <textarea> проверяет атрибут value.
        - Для остальных (div, span, p, button) проверяет внутренний текст.
        """
        if isinstance(element_or_dict, dict):
            for el, text in element_or_dict.items():
                self.verify_text(el, text)
            return self

        if expected_text is None:
            raise ValueError("Для одиночного элемента аргумент expected_text обязателен!")

        tag_name = element_or_dict().tag_name.lower()
        is_input = tag_name in ("input", "textarea")
    
        check_type = "value" if is_input else "text"
        expected = expected_text.strip()

        with allure.step(f"Проверяем {check_type} элемента: '{expected}'"):
            try:
                
                element_or_dict.should(be.visible)
            
                if is_input:
                    element_or_dict.should(have.value(expected))
                else:
                    element_or_dict.should(have.text(expected))
                
            except TimeoutException:
                actual = element_or_dict().get_attribute("value") if is_input else element_or_dict().text
                raise AssertionError(
                    f"❌ Element {check_type} mismatch!\n"
                    f"   Expected: '{expected}'\n"
                    f"   Actual: '{actual}'"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Error while verifying element {check_type}!\n"
                    f"   Expected: '{expected}'\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверка нескольких текстов в одном элементе")
    def verify_text_list(
        self,
        element: Any,
        expected_texts: list[str],
    ):
        """
        Проверяет, что один элемент содержит несколько текстов.
        Автоматически определяет: input (value) или div/span (text).
        :param element: Selene элемент
        :param expected_texts: Список ожидаемых текстов
        """
        if not isinstance(expected_texts, list):
            raise TypeError("Аргумент expected_texts должен быть списком!")

        tag_name = element().tag_name.lower()
        is_input = tag_name in ("input", "textarea")
        check_type = "value" if is_input else "text"

        for expected in expected_texts:
            expected = expected.strip()
            with allure.step(f"Проверяем {check_type} элемента: '{expected}'"):
                try:
                    element.should(be.visible)
                    if is_input:
                        element.should(have.value(expected))
                    else:
                        element.should(have.text(expected))
                except TimeoutException:
                    actual = element().get_attribute("value") if is_input else element().text
                    raise AssertionError(
                        f"❌ Element {check_type} mismatch!\n"
                        f"   Expected: '{expected}'\n"
                        f"   Actual: '{actual}'"
                    )
                except Exception as e:
                    raise AssertionError(
                        f"❌ Error while verifying element {check_type}!\n"
                        f"   Expected: '{expected}'\n"
                        f"   Error: {e}"
                    ) from e

        return self

    @allure.step("Проверка цвета телеметрии (NOT Cassandra)")
    def verify_telemetry_color_not_cassandra(
        self, green: bool = False, red: bool = False, blue: bool = False
    ):
        """
        Проверяет цвет всего блока телеметрии [data-wm-id="system-telemetry"].

        Используется на страницах, где НЕТ имени Кассандры:
        - Login Page
        - Registration Page
        - Password Recovery Page
        """
        if green:
            expected_color = "rgb(46, 204, 113)"
            color_name = "зелёный"
        elif red:
            expected_color = "rgb(231, 76, 60)"
            color_name = "красный"
        elif blue:
            expected_color = "rgb(77, 166, 255)"
            color_name = "синий"
        else:
            raise ValueError(
                "You must specify either green=True, red=True, or blue=True"
            )

        with allure.step(f"Ожидаемый цвет: {color_name}"):
            try:
                self.system_telemetry.should(be.visible)

                script = (
                    "return window.getComputedStyle("
                    "document.querySelector('[data-wm-id=\"system-telemetry\"]')"
                    ").color.replace('rgba(', 'rgb(').replace(', 1)', '');"
                )
                actual_color = browser.driver.execute_script(script)

                if actual_color != expected_color:
                    raise AssertionError(
                        f"❌ Telemetry color does not match!\n"
                        f"   Expected: {color_name} ({expected_color})\n"
                        f"   Actual: {actual_color}"
                    )

            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while verifying telemetry color!\n"
                    f"   Expected: {color_name} ({expected_color})\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверка цвета телеметрии (WITH Cassandra, игнорируя её имя)")
    def verify_telemetry_color_with_cassandra(
        self, green: bool = False, red: bool = False, blue: bool = False
    ):
        """
        Проверяет цвет ТОЛЬКО текста сообщения [data-wm-id="telemetry-message"],
        игнорируя цвет имени Кассандры.

        Используется на Dashboard Page, где имя ИИ и сообщение — разные элементы.
        """
        if green:
            expected_color = "rgb(46, 204, 113)"
            color_name = "зелёный"
        elif red:
            expected_color = "rgb(231, 76, 60)"
            color_name = "красный"
        elif blue:
            expected_color = "rgb(77, 166, 255)"
            color_name = "синий"
        else:
            raise ValueError(
                "You must specify either green=True, red=True, or blue=True"
            )

        telemetry_selector = "[id='typing-target'], [data-wm-id='telemetry-message']"

        with allure.step(f"Ожидаемый цвет сообщения: {color_name}"):
            try:

                element = browser.element(telemetry_selector)
                element.should(be.visible)

                script = """ 
                    return window.getComputedStyle(arguments[0]).color
                    .replace('rgba(', 'rgb(')
                    .replace(', 1)', '');
                """

                actual_color = browser.driver.execute_script(script, element())

                if actual_color != expected_color:
                    raise AssertionError(
                        f"❌ Telemetry message color does not match!\n"
                        f"   Expected: {color_name} ({expected_color})\n"
                        f"   Actual: {actual_color}"
                    )

            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while verifying telemetry message color!\n"
                    f"   Expected: {color_name} ({expected_color})\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверка CSS цвета элемента: {color_name}")
    def verify_element_color(
        self,
        element,
        color_name: str,
        check_color: bool = False,
        check_border: bool = False,
        check_background: bool = False,
    ):
        """
        Универсальная проверка CSS цвета элемента.
        """
        color_map = {
            "green":  "rgba(46, 204, 113, 1)",
            "yellow": "rgba(241, 196, 15, 1)",
            "red":    "rgba(231, 76, 60, 1)",
            "bright_red": "rgba(255, 77, 77, 0.8)",
            "gray":   "rgba(127, 140, 141, 1)",
            "gold":   "rgba(255, 215, 0, 0.8)",
            "blue":   "rgba(77, 166, 255, 0.8)",
        }

        expected_rgb = color_map.get(color_name.lower())
        assert expected_rgb is not None, f"❌ Неизвестный цвет: '{color_name}'."

        assert any([check_color, check_border, check_background]), (
            "❌ Ошибка вызова метода: передайте хотя бы один флаг True."
        )

        if check_color:
            # type: ignore[attr-defined] — говорит IDE игнорировать проверку типа для .value()
            element.should(have.css_property("color").value(expected_rgb))  # type: ignore[attr-defined]

        if check_border:
            element.should(have.css_property("border-color").value(expected_rgb))  # type: ignore[attr-defined]

        if check_background:
            element.should(have.css_property("background-color").value(expected_rgb))  # type: ignore[attr-defined]

        return self

    @allure.step("Проверка видимости и интерактивного состояния элемента или группы элементов")
    def verify_element_state(
        self,
        element_or_dict: dict[Any, str] | Any,
        expected_state: str | None = None,
    ):
        """
        Проверяет, что элемент виден и имеет заданное интерактивное состояние (enabled/disabled).
        Работает с кнопками, инпутами, селектами, чекбоксами.
        :param element_or_dict: Selene элемент ИЛИ словарь {локатор: состояние}
        :param expected_state: 'enabled' или 'disabled' (по умолчанию 'enabled')
        """
        if isinstance(element_or_dict, dict):
            for el, state in element_or_dict.items():
                self.verify_element_state(el, state)
            return self

        if expected_state is None:
            expected_state = "enabled"

        state_lower = expected_state.lower()

        with allure.step(f"Проверяем видимость и состояние элемента: {state_lower}"):
            try:

                element_or_dict.should(be.visible)
            
                if state_lower == "enabled":
                    element_or_dict.should(be.enabled)
                elif state_lower == "disabled":
                    element_or_dict.should(be.disabled)
                else:
                    raise ValueError(
                        f"❌ Неизвестное состояние: '{expected_state}'. "
                        f"Используйте: enabled, disabled"
                    )
            except (TimeoutException, ConditionNotMatchedError):
                raise AssertionError(
                    f"❌ Element state/visibility verification failed!\n"
                    f"   Expected: visible and {state_lower}\n"
                    f"   Timeout: element did not reach expected state in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Error while verifying element state!\n"
                    f"   Expected: {state_lower}\n"
                    f"   Error: {e}"
                ) from e

        return self
    
    @allure.step("Проверка видимости элемента или группы элементов")
    def verify_element_visibility(
        self,
        element_or_dict: dict[Any, str] | Any,
        expected_state: str | None = None,
    ):
        """
        Проверяет, виден элемент или скрыт.
        Поддерживаемые состояния: 'visible', 'hidden'.
        :param element_or_dict: Selene элемент ИЛИ словарь {локатор: состояние}
        :param expected_state: 'visible' или 'hidden' (по умолчанию 'visible')
        """
        if isinstance(element_or_dict, dict):
            for el, state in element_or_dict.items():
                self.verify_element_visibility(el, state)
            return self

        if expected_state is None:
            expected_state = "visible"

        state_lower = expected_state.lower()

        with allure.step(f"Проверяем видимость элемента: {state_lower}"):
            try:
                if state_lower == "visible":
                    element_or_dict.should(be.visible)
                elif state_lower == "hidden":
                    element_or_dict.should(be.hidden)
                else:
                    raise ValueError(
                        f"❌ Неизвестное состояние: '{expected_state}'. "
                        f"Используйте: visible, hidden"
                    )
            except TimeoutException:
                raise AssertionError(
                    f"❌ Element visibility verification failed!\n"
                    f"   Expected: {state_lower}\n"
                    f"   Timeout: element did not reach expected state in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Error while verifying element visibility!\n"
                    f"   Expected: {state_lower}\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверка кликабельности элемента")
    def verify_element_clickable(self, element: Any):
        """
        Проверяет, что элемент кликабелен (видим и не заблокирован).
        :param element: Selene элемент
        """
        with allure.step("Проверяем кликабельность элемента"):
            try:
    
                element.should(be.clickable)
            except TimeoutException:
                raise AssertionError(
                    "❌ Element clickability verification failed!\n"
                    "   Expected: clickable\n"
                    "   Timeout: element did not become clickable in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Error while verifying element clickability!\n"
                    f"   Expected: clickable\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверка наличия опций в селекте")
    def verify_select_options(self, select_element, expected_options: list[str]):
        """
        Проверяет, что в выпадающем списке есть все ожидаемые опции.
        """
        with allure.step(f"Ожидаемые опции: {expected_options}"):
            for option in expected_options:
                select_element.should(have.text(option))
        return self

    # endregion

    # ========================================================================
    # region 4️⃣ 💾 LOCALSTORAGE\SESSIONSTORAGE
    # ========================================================================
    @allure.step("Полная очистка хранилищ браузера")
    def clear_all_storages(self):
        """
        Полностью очищает localStorage и sessionStorage браузера.
        Используется для обеспечения стерильности тестового окружения.
        """
        with allure.step("Выполняем очистку localStorage и sessionStorage"):
            try:
                browser.driver.execute_script(
                    "localStorage.clear(); sessionStorage.clear();"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Failed to clear browser storages!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Установка повреждённых данных в хранилище")
    def set_corrupted_user_data(
        self, check_local: bool = False, check_session: bool = False
    ):
        """
        Записывает невалидный JSON в localStorage и/или sessionStorage
        под ключом 'currentUser'.

        Используется для тестирования graceful degradation системы
        (например, проверка редиректа при повреждённых данных).
        """
        if not check_local and not check_session:
            check_local = True
            check_session = True

        storages_to_corrupt = []
        if check_local:
            storages_to_corrupt.append("localStorage")
        if check_session:
            storages_to_corrupt.append("sessionStorage")

        for storage_name in storages_to_corrupt:
            with allure.step(f"Записываем 'broken' в {storage_name}.currentUser"):
                try:
                    browser.driver.execute_script(
                        f"{storage_name}.setItem('currentUser', 'broken');"
                    )
                except Exception as e:
                    raise AssertionError(
                        f"❌ Failed to set corrupted user data in {storage_name}!\n"
                        f"   Error: {e}"
                    ) from e

        return self

    @allure.step("Проверка состояния данных пользователя в хранилище")
    def verify_user_data_in_storage(
        self,
        expected_callsign: str | None = None,
        check_local: bool = False,
        check_session: bool = False,
        should_exist: bool = True,
    ):
        """
        Проверяет наличие или отсутствие пользователя в хранилищах.

        Args:
            expected_callsign: Ожидаемый позывной (например, 'NOVA' или 'KNOPA').
                            Если None — проверяет, что хранилище вообще пустое/не пустое.
            check_local: Флаг проверки localStorage.
            check_session: Флаг проверки sessionStorage.
            should_exist: Если True — проверяем наличие, если False — отсутствие.
        """
        if not check_local and not check_session:
            check_local = True
            check_session = True

        if expected_callsign is None:
            state_word = "не пустое" if should_exist else "пустое"

            if check_local:
                with allure.step(f"Проверяем, что localStorage {state_word}"):
                    registered_users_str = browser.driver.execute_script(
                        "return localStorage.getItem('registeredUsers');"
                    )
                    restored_users_str = browser.driver.execute_script(
                        "return localStorage.getItem('restoredUsers');"
                    )

                    registered_users = json.loads(registered_users_str) if registered_users_str else {}
                    restored_users = json.loads(restored_users_str) if restored_users_str else {}

                    has_any_user = bool(registered_users) or bool(restored_users)

                    if should_exist:
                        assert has_any_user, (
                            "❌ localStorage is completely empty, although data was expected.\n"
                            f"registeredUsers: {list(registered_users.keys())}\n"
                            f"restoredUsers: {list(restored_users.keys())}"
                        )
                    else:
                        assert not has_any_user, (
                            "❌ localStorage is not empty, although full cleanup was expected.\n"
                            f"registeredUsers: {list(registered_users.keys())}\n"
                            f"restoredUsers: {list(restored_users.keys())}"
                        )

            if check_session:
                with allure.step(f"Проверяем, что sessionStorage {state_word}"):
                    current_user_str = browser.driver.execute_script(
                        "return sessionStorage.getItem('currentUser');"
                    )

                    if should_exist:
                        assert current_user_str is not None, (
                            "❌ sessionStorage is empty, although currentUser was expected"
                        )
                    else:
                        assert current_user_str is None, (
                            f"❌ sessionStorage is not empty: {current_user_str}"
                        )

            return self

        callsign_upper = expected_callsign.upper()
        state_word = "присутствует" if should_exist else "отсутствует"

        if check_local:
            with allure.step(f"Проверяем {state_word} '{callsign_upper}' в localStorage"):
                registered_users_str = browser.driver.execute_script(
                    "return localStorage.getItem('registeredUsers');"
                )
                registered_users = json.loads(registered_users_str) if registered_users_str else {}

                restored_users_str = browser.driver.execute_script(
                    "return localStorage.getItem('restoredUsers');"
                )
                restored_users = json.loads(restored_users_str) if restored_users_str else {}

                is_in_registered = callsign_upper in registered_users
                is_in_restored = callsign_upper in restored_users

                if should_exist:
                    assert is_in_registered or is_in_restored, (
                        f"❌ Callsign '{callsign_upper}' is missing in localStorage.\n"
                        f"registeredUsers: {list(registered_users.keys())}\n"
                        f"restoredUsers: {list(restored_users.keys())}"
                    )
                else:
                    assert not (is_in_registered or is_in_restored), (
                        f"❌ Callsign '{callsign_upper}' still found in localStorage after cleanup.\n"
                        f"registeredUsers: {list(registered_users.keys())}\n"
                        f"restoredUsers: {list(restored_users.keys())}"
                    )

        if check_session:
            with allure.step(f"Проверяем {state_word} '{callsign_upper}' в sessionStorage"):
                current_user_str = browser.driver.execute_script(
                    "return sessionStorage.getItem('currentUser');"
                )

                if should_exist:
                    assert current_user_str is not None, (
                        "❌ Key 'currentUser' is missing in sessionStorage"
                    )
                    try:
                        current_user = json.loads(current_user_str)
                    except json.JSONDecodeError:
                        raise AssertionError(
                            f"❌ Data in 'currentUser' is not valid JSON: {current_user_str}"
                        )

                    actual_callsign = current_user.get("callsign", "").upper()
                    assert actual_callsign == callsign_upper, (
                        f"❌ Expected callsign '{callsign_upper}', got '{actual_callsign}'"
                    )
                else:
                    if current_user_str is not None:
                        try:
                            current_user = json.loads(current_user_str)
                            actual_callsign = current_user.get("callsign", "").upper()
                            assert actual_callsign != callsign_upper, (
                                f"❌ User '{callsign_upper}' is still active in sessionStorage"
                            )
                        except json.JSONDecodeError:
                            pass

        return self

    @allure.step("Проверка ключа(ей) в sessionStorage: {keys} (ожидается: {expected_present})")
    def verify_session_storage_key(self, keys: str | list[str], expected_present: bool = True):
        """
        Универсальная проверка наличия/отсутствия ключа или списка ключей в sessionStorage.

        :param keys: Имя ключа (str) или список имён (list[str]),
                    например 'DestinationCard1' или ['DestinationCard1', 'DirectiveCard2'].
        :param expected_present:
            True  — ключ(и) должны присутствовать и содержать валидный JSON.
            False — ключ(и) должны отсутствовать (проверка каскадного сброса).
        """
  
        keys_list = [keys] if isinstance(keys, str) else keys

        for key in keys_list:
            with allure.step(f"Проверяем ключ '{key}'"):
                value = browser.driver.execute_script(f"return sessionStorage.getItem('{key}');")

                if expected_present:
                    assert value is not None, (
                        f"❌ Key '{key}' is expected to be present in sessionStorage, but was not found."
                    )

                    try:
                        json.loads(value)
                    except (json.JSONDecodeError, TypeError):
                        raise AssertionError(
                            f"❌ Key '{key}' was found, but contains invalid JSON: {value}"
                        )
                else:

                    assert value is None, (
                        f"❌ Key '{key}' is expected to be absent from sessionStorage, but was found: {value}"
                    )

        return self

    @allure.step("Проверка содержимого sessionStorage: '{key_name}'")
    def verify_session_storage_content(self, key_name: str, expected_data: dict):
        """
        Проверяет, что в sessionStorage по указанному ключу хранятся ожидаемые данные.
    
        :param key_name: Имя ключа в sessionStorage (например, 'DestinationCard1', 'DirectiveCard2')
        :param expected_data: Словарь с ожидаемыми данными
        """
    
        actual_value = browser.driver.execute_script(f"return sessionStorage.getItem('{key_name}');")
    
        assert actual_value is not None, (
            f"❌ Key '{key_name}' not found in sessionStorage. "
            f"Expected data: {expected_data}"
        )
    
        try:
            actual_data = json.loads(actual_value)
        except json.JSONDecodeError as e:
            raise AssertionError(
                f"❌ Key '{key_name}' contains invalid JSON: {actual_value}\n"
                f"Error: {e}"
            )

        assert actual_data == expected_data, (
            f"❌ SessionStorage content mismatch for key '{key_name}'.\n"
            f"Expected: {expected_data}\n"
            f"Actual:   {actual_data}"
        )
    
        return self

    # endregion

    # ========================================================================
    # region 5️⃣ 🛠️ СЛУЖЕБНЫЕ МЕТОДЫ
    # ========================================================================

    def fast_forward_uplink(self):
        """
        Мгновенно пропускает анимацию аплинка через sessionStorage.
        Идеально для вставки в фикстуру перед тестами других страниц.
        """
        browser.driver.execute_script("sessionStorage.setItem('uplinkCompleted', 'true');")
        
        return self

    @allure.step("Ожидание синхронизации данных ({seconds} сек.)")
    def wait_for_data_sync(self, seconds: float = 1.0):
        """
        Ожидание синхронизации данных и отрисовки UI.
        Используется для стабилизации состояния перед проверками.
        """
        time.sleep(seconds)
        return self


    # endregion

    # ========================================================================
    # region 6️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка содержимого кнопок навигации")
    def check_button_content(
        self,
        button_id_or_dict: dict[str, str] | str,
        expected_text: str | None = None,
    ):
        """
        Проверяет наличие и текстовое содержимое кнопки навигации.
        :param button_id_or_dict: ID кнопки (str) ИЛИ словарь {id: текст}
        :param expected_text: Ожидаемый текст (обязателен, если передан один ID)
        """
        if isinstance(button_id_or_dict, dict):
            for btn_id, text in button_id_or_dict.items():
                self.check_button_content(btn_id, text)
            return self

        if expected_text is None:
            raise ValueError("Для одиночной кнопки аргумент expected_text обязателен!")

        with allure.step(f"Проверяем кнопку {button_id_or_dict}"):
            try:
                btn = browser.element(f'[data-wm-id="{button_id_or_dict}"]')
                btn.should(be.visible).should(be.enabled)

                actual_text = btn.get(query.text)

                assert expected_text in actual_text, (
                    f"❌ Text of button {button_id_or_dict} does not match!\n"
                    f"   Expected substring: '{expected_text}'\n"
                    f"   Actual text: '{actual_text}'"
                )
            except TimeoutException: 
                raise AssertionError(
                    f"❌ Button {button_id_or_dict} not found or not visible!\n"
                    f"   Expected text: {expected_text}\n"
                    f"   Timeout: element did not appear in time"
                )
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while checking button {button_id_or_dict}!\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Проверка атрибута href кнопки навигации")
    def check_button_href(
        self,
        button_id_or_dict: dict[str, str] | str,
        expected_href: str | None = None,
    ):
        """
        Проверяет, что атрибут href кнопки заканчивается на ожидаемое значение.
        :param button_id_or_dict: ID кнопки (str) ИЛИ словарь {id: href}
        :param expected_href: Ожидаемое окончание href (обязателен, если передан один ID)
        """

        if isinstance(button_id_or_dict, dict):
            for btn_id, href in button_id_or_dict.items():
                self.check_button_href(btn_id, href)
            return self

        if expected_href is None:
            raise ValueError("Для одиночной кнопки аргумент expected_href обязателен!")

        with allure.step(f"Проверяем href кнопки {button_id_or_dict}"):
            btn = browser.element(f'[data-wm-id="{button_id_or_dict}"]')
            btn.should(be.visible)

            actual_href = btn.get(query.attribute('href'))

            assert actual_href.endswith(expected_href), (
                f"❌ Invalid href for button {button_id_or_dict}!\n"
                f"   Expected to end with: {expected_href}\n"
                f"   Actual value: {actual_href}"
            )
        return self

    @allure.step("Проверяем значение поля")
    def verify_field_value(self, element, expected_value: str):
        """Проверяет, что поле ввода содержит ожидаемое значение."""
        try:
            element.should(have.value(expected_value))
        except TimeoutException:
            actual_value = element().get_attribute("value")
            raise AssertionError(
                f"❌ Field value mismatch!\n"
                f"   Expected: '{expected_value}'\n"
                f"   Actual: '{actual_value}'"
            )
        return self

    @allure.step("Проверка ограничения максимальной длины поля")
    def verify_max_length(self, element, max_length: int, char: str = "A"):
        """Универсальный метод проверки maxlength."""
        with allure.step(f"Проверка лимита: {max_length} символов"):
            try:
                element.clear()
                element.type(char * max_length)

                current_value = element().get_attribute("value") or ""

                if len(current_value) != max_length:
                    raise AssertionError(
                        f"❌ Length mismatch before extra char!\n"
                        f"   Expected: {max_length}\n"
                        f"   Actual: {len(current_value)}"
                    )

                try:
                    element.type(char)
                except WebDriverException:
                    pass

                final_value = element().get_attribute("value") or ""
                if len(final_value) != max_length:
                    raise AssertionError(
                        f"❌ Max length limit failed! Extra character was added.\n"
                        f"   Expected: {max_length}\n"
                        f"   Actual: {len(final_value)}"
                    )

            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while verifying max length!\n"
                    f"   Max length: {max_length}\n"
                    f"   Error: {e}"
                ) from e

        return self

    @allure.step("Проверяем состояние поля: пустое и (только для чтения / редактируемое)")
    def verify_empty_field_state(
        self,
        element_or_dict: dict[Any, bool] | Any,
        is_readonly: bool | None = None,
    ):
        """
        Проверяет, что поле ввода пустое и имеет (или не имеет) атрибут readonly.
        :param element_or_dict: Selene элемент ИЛИ словарь {локатор: is_readonly}
        :param is_readonly: True — поле readonly, False — редактируемое.
                            Обязателен, если передан один элемент.
        """

        if isinstance(element_or_dict, dict):
            for el, readonly_flag in element_or_dict.items():
                self.verify_empty_field_state(el, readonly_flag)
            return self

        # Проверка аргументов для одиночного элемента
        if is_readonly is None:
            raise ValueError("Для одиночного элемента аргумент is_readonly обязателен!")

        state_desc = "readonly" if is_readonly else "editable"

        with allure.step(f"Поле должно быть пустым и {state_desc}"):
            try:
                element_or_dict.should(have.value(""))
            except TimeoutException:
                actual_value = element_or_dict().get_attribute("value")
                raise AssertionError(
                    f"❌ Field is not empty!\n"
                    f"   Expected value: ''\n"
                    f"   Actual value: '{actual_value}'"
                )

            try:
                if is_readonly:
                    element_or_dict.should(have.attribute("readonly"))
                else:
                    element_or_dict.should(have.no.attribute("readonly"))
            except TimeoutException:
                actual_readonly_val = element_or_dict().get_attribute("readonly")
                raise AssertionError(
                    f"❌ Field is not {state_desc}!\n"
                    f"   Expected: attribute 'readonly' to be "
                    f"{'present' if is_readonly else 'absent'}\n"
                    f"   Actual readonly attribute value: '{actual_readonly_val}'"
                )

        return self

    @allure.step("Проверка появления контейнера ошибки")
    def should_show_error_container(self, element: Element, expected_text: str):
        """Проверяет, что контейнер ошибки отображается и содержит верный текст."""
        with allure.step(f"Ожидаемый текст ошибки: '{expected_text}'"):
            try:
                element.should(be.visible).should(have.text(expected_text))
            except TimeoutException:
                raise AssertionError(
                    f"❌ Error container not visible or text mismatch!\n"
                    f"   Expected text: '{expected_text}'\n"
                    f"   Timeout: element did not appear in time"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Unexpected error while checking error container!\n"
                    f"   Expected text: '{expected_text}'\n"
                    f"   Error: {e}"
                ) from e
        return self

    @allure.step("Проверка атрибута элемента или группы элементов")
    def verify_attribute(
        self,
        element_or_dict: dict[Any, str] | Any,
        attr_name: str,
        expected_value: str | None = None,
    ):
        """
        Универсальная проверка атрибута элемента.
        :param element_or_dict: Selene элемент ИЛИ словарь {локатор: ожидаемое значение}
        :param attr_name: Имя атрибута (например, 'class', 'href', 'data-state')
        :param expected_value: Ожидаемое значение атрибута.
        """

        if isinstance(element_or_dict, dict):
            for el, value in element_or_dict.items():
                self.verify_attribute(el, attr_name, value)
            return self

        if expected_value is None:
            raise ValueError("Для одиночного элемента аргумент expected_value обязателен!")

        with allure.step(f"Проверяем атрибут '{attr_name}' == '{expected_value}'"):
            try:
                element_or_dict.should(have.attribute(attr_name).value(expected_value))  # type: ignore
            except TimeoutException:
    
                actual_value = element_or_dict().get_attribute(attr_name)
                raise AssertionError(
                    f"❌ Attribute verification failed!\n"
                    f"   Expected attribute '{attr_name}' to be '{expected_value}'\n"
                    f"   Actual value: '{actual_value}'"
                )
            except Exception as e:
                raise AssertionError(
                    f"❌ Error while verifying attribute!\n"
                    f"   Attribute: '{attr_name}'\n"
                    f"   Expected: '{expected_value}'\n"
                    f"   Error: {e}"
                ) from e

        return self
    
    @allure.step("✨ Проверка CSS-эффектов при ховере")
    def verify_hover_effects(self, element, name, expected_scale=1.15, tolerance=0.2):
        """
        Наводит курсор на элемент и проверяет CSS-эффекты (transform и border-color).
    
        :param element: Элемент (кнопка)
        :param name: Название элемента для логов (например, "Sun")
        :param expected_scale: Ожидаемое значение scale (по умолчанию 1.15)
        :param tolerance: Допуск для scale (по умолчанию 0.2)
        """
        with allure.step(f"Наводим курсор на '{name}' и получаем computed CSS-свойства"):
            try:
                
                element.should(be.visible).should(be.enabled)
                element.hover()

                styles = browser.driver.execute_script(
                    """
                    const el = arguments[0];
                    const computed = window.getComputedStyle(el);
                    return {
                        transform: computed.transform,
                        borderColor: computed.borderColor
                    };
                    """,
                    element(), 
                )

                transform = styles["transform"]
                border_color = styles["borderColor"]

                with allure.step(f"🔍 transform = {transform}"):
                    pass
                with allure.step(f" border-color = {border_color}"):
                    pass

                matrix_match = re.search(r"matrix\(([\d.]+)", transform)
                assert matrix_match, f"❌ Не удалось извлечь значение из transform: {transform}"

                scale_value = float(matrix_match.group(1))
            
                assert abs(scale_value - expected_scale) <= tolerance, (
                    f"❌ Ошибка transform для '{name}'!\n"
                    f"Ожидалось: scale({expected_scale}) ± {tolerance}\n"
                    f"Получено:  scale({scale_value})"
                )

                # 4. Проверка border-color (синий цвет Кассандры)
                assert (
                    "77" in border_color and "166" in border_color and "255" in border_color
                ), (
                    f" Ошибка border-color для '{name}'!\n"
                    f"Ожидалось: rgba(77, 166, 255, 1)\n"
                    f"Получено:  {border_color}"
                )

            except TimeoutException:
                raise AssertionError(
                    f"❌ Кнопка '{name}' не найдена!\n"
                    f"   Timeout: элемент не появился в DOM или не стал видимым"
                )
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(
                    f"❌ Неожиданная ошибка при проверке ховера '{name}'!\n"
                    f"   Error: {e}"
                ) from e
            
        return self