from typing import Any

import allure
from selene import be, browser, have
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    ElementNotInteractableException,
)

from pages.core import CorePage
from tests import data


class DashboardPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # URL
    PATH = data.DASHBOARD_URL

    # Нижние кнопки
    uplink_btn = browser.element('[data-wm-id="uplink-btn"]')
    logout_btn = browser.element('[data-wm-id="logout-btn"]')

    # Информационные панели
    role_tooltip = browser.element('[data-wm-id="info-panel-role"] .info-tooltip')
    role_panel = browser.element('[data-wm-id="info-panel-role"]')
    role_icon = browser.element('[data-wm-id="role-icon"]')
    role_label = browser.element('[data-wm-id="role-label"]')
    user_tooltip = browser.element('[data-wm-id="info-panel-user"] .info-tooltip')
    user_panel = browser.element('[data-wm-id="info-panel-user"]')
    user_icon = browser.element('[data-wm-id="user-icon"]')
    user_label = browser.element('[data-wm-id="user-label"]')
    user_status = browser.element('[data-wm-id="status-dot"]')

    # Служебные элементы (для тестов анимации и состояний)
    progress_fill = browser.element("#progress-fill")
    progress_text = browser.element("#progress-text")
    progress_container = browser.element("#uplink-progress-container")

    # === Модалка настроек (404-заглушка) ===
    settings_overlay = browser.element('[data-wm-id="settings-overlay"]')
    settings_modal = browser.element('[data-wm-id="settings-modal"]')
    settings_close_btn = browser.element('[data-wm-id="btn-close-settings"]')
    settings_title = browser.element('[data-wm-id="settings-title"]')
    settings_signal_icon = browser.element('[data-wm-id="settings-signal-icon"]')
    settings_error_code = browser.element('[data-wm-id="settings-error-code"]')
    settings_error_title = browser.element('[data-wm-id="settings-error-title"]')
    settings_error_desc = browser.element('[data-wm-id="settings-error-desc"]')
    settings_terminal = browser.element('[data-wm-id="settings-terminal"]')
    settings_back_btn = browser.element('[data-wm-id="settings-back-btn"]')

    # Добавляем коллекция для метода check_progress_bar_appeared_once
    progress_bars = browser.all("#progress-fill")

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("Открытие страницы дашборда")
    def open(self):
        """Открывает страницу дашборда и проверяет её загрузку.

        Returns:
            self: Экземпляр Dashboard page для chaining-а методов.
        """
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.DASHBOARD_URL)
            self.uplink_btn.should(be.visible)

        return self

    @allure.step("Переход в Galaxy Map")
    def navigate_to_galaxy_map(self):
        """
        Кликает по кнопке 'Galaxy Map', проверяет URL и возвращается на Dashboard.
        """
        self._click(self.galaxy_map_btn, "Galaxy Map")
        self.wait_for_url(data.GALAXY_MAP_URL)
        self.click_dashboard()
        self.wait_for_url(data.DASHBOARD_URL)

        return self

    @allure.step("Переход в Flight-calc")
    def navigate_to_flight_cal(self):
        """
        Кликает по кнопке 'Flight-calc', проверяет URL и возвращается на Dashboard.
        """
        self._click(self.flight_calc_btn, "Flight-calc")
        self.wait_for_url(data.FLIGHT_CALC_URL)
        self.click_dashboard()
        self.wait_for_url(data.DASHBOARD_URL)

        return self

    @allure.step("Переход в CIS Table")
    def navigate_to_cis_index_table(self):
        """
        Кликает по кнопке 'CIS Table', проверяет URL и возвращается на Dashboard.
        """
        self._click(self.cis_index_table_btn, "CIS Table")
        self.wait_for_url(data.CIS_INDEX_TABLE_URL)
        self.click_dashboard()
        self.wait_for_url(data.DASHBOARD_URL)

        return self

    @allure.step("Переход в Mission Control")
    def navigate_to_mission_control(self):
        """
        Кликает по кнопке 'Mission Control', проверяет URL и возвращается на Dashboard.
        """
        self._click(self.mission_control_btn, "Mission Control")
        self.wait_for_url(data.MISSION_CONTROL_URL)
        self.click_dashboard()
        self.wait_for_url(data.DASHBOARD_URL)

        return self

    @allure.step("Переход в Settings")
    def navigate_to_settings(self):
        """
        Кликает по кнопке 'Settings', проверяет URL и возвращается на Dashboard.
        """
        self._click(self.cassandra_settings_btn, "Cassandra Settings")
        self.wait_for_url(data.DASHBOARD_URL)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ 🖱️ Методы для кнопок
    # ========================================================================

    @allure.step("Нажатие кнопки Galaxy Map")
    def click_galaxy_map(self):
        """Нажимает кнопку перехода на карту галактики."""
        with allure.step("Кликаем по кнопке Galaxy Map"):
            self._click(self.galaxy_map_btn, "Galaxy Map")

        return self

    @allure.step("Нажатие кнопки Flight Calc")
    def click_flight_calc(self):
        """Нажимает кнопку перехода к калькулятору полёта."""
        with allure.step("Кликаем по кнопке Flight Calc"):
            self._click(self.flight_calc_btn, "Flight Calc")

        return self

    @allure.step("Нажатие кнопки CIS Index Table")
    def click_cis_index_table(self):
        """Нажимает кнопку перехода к таблице CIS Index."""
        with allure.step("Кликаем по кнопке CIS Index Table"):
            self._click(self.cis_index_table_btn, "CIS Index Table")

        return self

    @allure.step("Нажатие кнопки Mission Control")
    def click_mission_control(self):
        """Нажимает кнопку перехода к Mission Control."""
        with allure.step("Кликаем по кнопке Mission Control"):
            self._click(self.mission_control_btn, "Mission Control")

        return self

    @allure.step("Нажатие кнопки Settings")
    def click_settings(self):
        """Нажимает кнопку перехода к настройкам Cassandra."""
        with allure.step("Кликаем по кнопке Settings"):
            self._click(self.cassandra_settings_btn, "Settings")

        return self

    @allure.step("Нажатие кнопки Uplink")
    def click_uplink(self):
        """Нажимает кнопку инициализации системы Uplink."""
        with allure.step("Кликаем по кнопке Uplink"):
            self._click(self.uplink_btn, "Uplink")

        return self

    @allure.step("Нажатие кнопки Logout")
    def click_logout(self):
        """Нажимает кнопку выхода из системы Logout."""
        with allure.step("Кликаем по кнопке Logout"):
            self._click(self.logout_btn, "Logout")
            
        return self

    @allure.step("Выполняем 3 клика по кнопке 'Uplink'")
    def spam_click_diagnostics(self, times: int = 3):
        """
        Выполняет серию быстрых нативных кликов по кнопке Uplink.

        Использует прямой доступ к Selenium WebDriver, чтобы избежать
        проблем с повторным поиском элемента в Selene 2.x.
        Ошибки клика по неактивному элементу игнорируются.

        Args:
            times: Количество попыток клика. По умолчанию 3.

        Returns:
            self: Экземпляр страницы для цепочки вызовов.
        """
        native_btn = browser.driver.find_element(
            "css selector", '[data-wm-id="uplink-btn"]'
        )

        for _ in range(times):
            try:
                native_btn.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                pass

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Ожидание полной активации Uplink")
    def wait_for_uplink_complete(self, callsign: str, timeout: int = 40):
        """
        Ждёт полной активации Uplink:
        1. Ожидает появления "SYSTEM READY" в телеметрии
        2. Проверяем полный текст телеметрии с позывным
        3. Ожидаем исчезновения прогресс-бара (гарантия завершения JS и записи в localStorage)
        """
        expected_full_text = (
            f"> CASSANDRA: {callsign}, SYSTEM READY FOR WORK. AWAITING COMMANDS."
        )

        with allure.step(f"Ожидаем 'SYSTEM READY' в телеметрии (timeout: {timeout}s)"):
            self.system_telemetry.with_(timeout=timeout).should(
                have.text("SYSTEM READY")
            )

        with allure.step("Проверяем полный текст телеметрии"):
            self.verify_text(self.system_telemetry, expected_text=expected_full_text)

        with allure.step(
            "Ожидаем исчезновения прогресс-бара (маяк полной готовности и записи в localStorage)"
        ):
            browser.element("#uplink-progress-container").should(be.hidden)

        return self

    def verify_progress_bar_appeared_once(self):
        """Проверяет, что прогресс-бар появился и он ровно один (нет дубликатов от спама)."""
        self.progress_container.should(be.visible)

        assert (
            len(self.progress_bars) == 1
        ), f"Ожидался 1 прогресс-бар, найдено: {len(self.progress_bars)}"

        return self

    @allure.step("Проверка активации кнопок после Uplink")
    def verify_uplink_buttons_activated(self):
        """
        Проверяет, что после полной активации Uplink все элементы (панели и кнопки)
        перешли в активное состояние (enabled).
        """
        with allure.step("Проверяем 8 элементов (2 панели + 6 кнопок) на состояние enabled"):
            self.verify_element_state({
                self.role_panel: "enabled",
                self.user_panel: "enabled",
                self.logout_btn: "enabled",
                self.galaxy_map_btn: "enabled",
                self.flight_calc_btn: "enabled",
                self.cis_index_table_btn: "enabled",
                self.mission_control_btn: "enabled",
                self.cassandra_settings_btn: "enabled",
            })

        return self

    @allure.step("Проверка неактивности кнопок Planet Bar в состоянии panel-offline")
    def verify_planet_bar_buttons_inactive(
        self, expected_url: str = "/dashboard.html", timeout_per_button: int = 30
    ):
        """
        Проверяет, что все 5 кнопок Planet Bar неактивны до полной активации Uplink:
        1. Для каждой кнопки: ждём появления → кликаем → проверяем URL
        2. После всех кликов проверяем pointer-events: none для всех

        Args:
            expected_url: Ожидаемый URL (по умолчанию /dashboard.html)
            timeout_per_button: Максимальное время ожидания появления каждой кнопки
        """
        planet_bar_buttons = [
            ("Galaxy Map", self.galaxy_map_btn, "nav-galaxy-map-btn"),
            ("Flight Calc", self.flight_calc_btn, "nav-flight-calc-btn"),
            ("CIS Index Table", self.cis_index_table_btn, "nav-cis-index-table-btn"),
            ("Mission Control", self.mission_control_btn, "nav-mission-control-btn"),
            ("Nav Settings", self.cassandra_settings_btn, "nav-cassandra-settings-btn"),
        ]

        with allure.step("Кликаем по каждой кнопке и проверяем, что URL не изменился"):
            for btn_name, btn_element, btn_id in planet_bar_buttons:
                btn_element.with_(timeout=timeout_per_button).should(be.visible)

                # Нативный клик (ошибки игнорируются, так как кнопки неактивны)
                native_btn = browser.driver.find_element("css selector", f'[data-wm-id="{btn_id}"]')
                try:
                    native_btn.click()
                except (ElementClickInterceptedException, ElementNotInteractableException):
                    pass

                current_url = browser.driver.current_url
                assert expected_url in current_url, (
                    f"❌ URL changed after clicking {btn_name}!\n"
                    f"   Expected URL containing: {expected_url}\n"
                    f"   Current: {current_url}"
                )

        with allure.step("Проверяем pointer-events: none для всех кнопок Planet Bar"):
            selectors = [f'[data-wm-id="{btn_id}"]' for _, _, btn_id in planet_bar_buttons]
            
            script = """
                const selectors = arguments[0];
                return selectors.map(sel => {
                    const btn = document.querySelector(sel);
                    return {
                        id: btn.getAttribute('data-wm-id'),
                        pointerEvents: window.getComputedStyle(btn).pointerEvents
                    };
                });
            """
            button_states = browser.driver.execute_script(script, selectors)

            errors = [
                f"   {state['id']}: expected 'none', got '{state['pointerEvents']}'"
                for state in button_states
                if state["pointerEvents"] != "none"
            ]

            assert not errors, "❌ Planet Bar buttons are not inactive!\n" + "\n".join(errors)

        return self

    @allure.step("Валидация завершения прогресс-бара")
    def verify_progress_bar_completion(self, timeout: int = 35):
        """
        Упрощенная и надежная проверка прогресс-бара.
        Вместо проверки каждого кадра анимации, мы проверяем факт успешного завершения.
        """
        with allure.step("Проверяем, что прогресс-бар виден в начале"):
            self.progress_container.should(be.visible)

        with allure.step("Ожидаем, что прогресс-бар завершится и контейнер исчезнет"):
            self.progress_container.with_(timeout=timeout).should(be.hidden)

        return self

    @allure.step("Проверка неактивности кнопки Logout до полной активации")
    def verify_logout_button_inactive(self, timeout: int = 30):
        """
        Проверяет, что кнопка Logout неактивна до полной активации Uplink:
        1. Ждём появления кнопки Logout
        2. Пытаемся кликнуть (нативный Selenium)
        3. Проверяем pointer-events: none

        Args:
            timeout: Максимальное время ожидания появления кнопки
        """
        with allure.step("Ждём появления кнопки Logout"):
            self.logout_btn.with_(timeout=timeout).should(be.visible)

        with allure.step("Пытаемся кликнуть на неактивную кнопку Logout"):
            try:
                native_btn = browser.driver.find_element(
                    "css selector", '[data-wm-id="logout-btn"]'
                )
                native_btn.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                pass

        with allure.step("Проверяем pointer-events: none для кнопки Logout"):
            script = """
                const btn = document.querySelector('[data-wm-id="logout-btn"]');
                return window.getComputedStyle(btn).pointerEvents;
            """
            pointer_events = browser.driver.execute_script(script)

            assert pointer_events == "none", (
                f"❌ Logout button pointer-events is not 'none'!\n"
                f"   Expected: none\n"
                f"   Actual: {pointer_events}"
            )

        return self

    @allure.step("Проверка данных в информационных панелях")
    def verify_panels_data(self, expected_role: str, expected_user: str):
        """
        Проверяет корректность данных в Role Panel и User Panel.

        Args:
            expected_role: Ожидаемая роль (например, "SPECIALIST")
            expected_user: Ожидаемый позывной (например, "AURORA")

        Returns:
            self: Экземпляр DashboardPage для chaining-а методов.
        """
        with allure.step(f"Проверка данных панелей (Роль: {expected_role}, Юзер: {expected_user})"):
            self.role_label.should(have.exact_text(expected_role))
            self.user_label.should(have.exact_text(expected_user))

        return self

    @allure.step("Проверка состояния панелей: panel-offline, некликабельны, тултипы скрыты")
    def verify_panels_are_offline(self):
        """
        Комплексная проверка состояния панелей до нажатия Uplink:
        1. Присутствует класс 'panel-offline'
        2. Панели не кликабельны (pointer-events: none)
        3. Тултипы скрыты (display: none)
        """
        panels = [
            ("Role Panel", self.role_panel, self.role_tooltip),
            ("User Panel", self.user_panel, self.user_tooltip),
        ]

        for name, panel, tooltip in panels:
            with allure.step(f"Проверка {name} (оффлайн, некликабельна, тултип скрыт)"):
                panel.should(have.css_class("panel-offline"))
                panel.should(have.css_property("pointer-events").value("none"))  # type: ignore
                tooltip.should(have.css_property("display").value("none"))       # type: ignore

        return self

    @allure.step("Проверка динамических данных в тултипах (Level и ID)")
    def verify_tooltips_dynamic_data(self, user_data: dict):
        """
        Проверяет подстановку данных в тултипы:
        - Role Panel: 'Access: Level X'
        - User Panel: 'ID: Y'

        Args:
            user_data: Словарь с данными пользователя из data.py.
        """
        expected_level = user_data["access_level"]
        expected_id = user_data["id"]

        with allure.step(
            f"Проверяем тултип Role Panel (Access: Level {expected_level})"
        ):
            self.role_panel.hover()
            self.role_tooltip.should(be.visible)
            self.role_tooltip.should(have.text(f"Access: Level {expected_level}"))

        with allure.step(f"Проверяем тултип User Panel (ID: {expected_id})"):
            self.user_panel.hover()
            self.user_tooltip.should(be.visible)
            self.user_tooltip.should(have.text(f"ID: {expected_id}"))

        browser.element("body").click()

        return self

    @allure.step("Проверка, что кнопка Uplink стала неактивной")
    def verify_uplink_button_disabled(self):
        """
        Проверяет, что после завершения загрузки кнопка Uplink:
        1. Потеряла пульсацию (класс uplink-active удалён).
        2. Приобрела класс uplink-inactive.
        3. Стала некликабельной (pointer-events: none).
        4. Стала полупрозрачной (opacity: 0.5).
        """
        with allure.step("Проверяем состояние кнопки Uplink"):
            self.uplink_btn.should(have.no.css_class("uplink-active"))
            self.uplink_btn.should(have.css_class("uplink-inactive"))

            script = """
                const btn = document.querySelector('[data-wm-id="uplink-btn"]');
                const style = window.getComputedStyle(btn);
                return {
                    pointerEvents: style.pointerEvents,
                    opacity: style.opacity
                };
            """
            actual_state = browser.driver.execute_script(script)

            assert actual_state["pointerEvents"] == "none", (
                f"pointer-events: expected 'none', got '{actual_state['pointerEvents']}'"
            )
            assert actual_state["opacity"] == "0.5", (
                f"opacity: expected '0.5', got '{actual_state['opacity']}'"
            )

        return self

    @allure.step(
        "Проверка состояния элемента Дашборда по CSS-классам (panel-online / panel-offline)"
    )
    def verify_dashboard_element_state(
        self,
        element_or_dict: dict[Any, str] | Any,
        expected_state: str | None = None,
    ):
        """
        Проверяет, что элемент Дашборда виден и имеет заданное состояние,
        определяемое CSS-классами (вместо HTML-атрибута disabled).

        Используется для кнопок и панелей Дашборда, где блокировка реализована
        через классы panel-offline / panel-online и CSS pointer-events.

        :param element_or_dict: Selene элемент ИЛИ словарь {элемент: состояние}
        :param expected_state: 'enabled' (panel-online) или 'disabled' (panel-offline)
        """
        if isinstance(element_or_dict, dict):
            for el, state in element_or_dict.items():
                self.verify_dashboard_element_state(el, state)
            return self

        if expected_state is None:
            expected_state = "enabled"

        state_lower = expected_state.lower()

        if state_lower not in ("enabled", "disabled"):
            raise ValueError(
                f"❌ Неизвестное состояние: '{expected_state}'. Используйте: enabled, disabled"
            )

        with allure.step(f"Проверяем состояние элемента Дашборда: {state_lower}"):
            if state_lower == "enabled":
                element_or_dict.should(have.css_class("panel-online"))
            elif state_lower == "disabled":
                element_or_dict.should(have.css_class("panel-offline"))

        return self

    # endregion
