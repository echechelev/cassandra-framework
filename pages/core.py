import json
import logging
import re
import time
from contextlib import suppress
from typing import Any

logger = logging.getLogger(__name__)
import allure
from selene import be, browser, have, query
from selene.core.entity import Element
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait


class CorePage:
    """Общие методы и локаторы."""

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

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

    # Общие панели
    tech_panel = browser.element('[data-wm-id="tech-panel"]')
    info_description = browser.element('[data-wm-id="info-description"]') 

    # Общие поля формы пользователя
    sum_callsign = browser.element('[data-wm-id="sum-callsign"]')
    sum_role = browser.element('[data-wm-id="sum-role"]')
    sum_function = browser.element('[data-wm-id="sum-function"]')
    sum_id = browser.element('[data-wm-id="sum-id"]')

    # Телеметрия: сообщение (строка для JS + элемент для проверок)
    system_telemetry = browser.element('[data-wm-id="system-telemetry"]')
    telemetry_message_selector = "[id='typing-target'], [data-wm-id='telemetry-message']"

    # endregion

    # ========================================================================
    # region 1️⃣ 🧭 Навигация
    # ========================================================================

    @allure.step("Открытие страницы")
    def open_url(self, url: str):
        """Открывает переданный URL в браузере."""
        with allure.step(f"URL: {url}"):
            browser.open(url)

        return self

    @allure.step("Ожидание перехода на URL")
    def wait_for_url(
        self, expected_url_part: str, element_to_wait: Element | None = None
    ):
        """
        Ждет появления элемента (если передан) и перехода на URL, содержащий ожидаемую часть.

        Args:
            expected_url_part: Ожидаемая часть URL.
            element_to_wait: Selene-элемент для ожидания появления (по умолчанию None).
        """
        if element_to_wait is not None:
            with allure.step("Ожидаем появление элемента"):
                element_to_wait.should(be.visible)

        with allure.step(f"Ожидаем URL, содержащий: '{expected_url_part}'"):
            browser.should(have.url_containing(expected_url_part))

        return self

    @allure.step("Ожидание точного совпадения URL (строгая проверка)")
    def wait_for_url_strict(
        self, expected_url: str, element_to_wait: Element | None = None
    ):
        """
        Ждет появления элемента (если передан) и перехода на URL, заканчивающийся на ожидаемую часть.

        Args:
            expected_url: Ожидаемое окончание URL.
            element_to_wait: Selene-элемент для ожидания появления (по умолчанию None).
        """
        if element_to_wait is not None:
            with allure.step("Ожидаем появление элемента"):
                element_to_wait.should(be.visible)

        with allure.step(f"Ожидаем URL, заканчивающийся на: '{expected_url}'"):
            WebDriverWait(browser.driver, 10).until(
                lambda driver: driver.current_url.endswith(expected_url)
            )

        return self

    @allure.step("Открытие страницы без авторизации")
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

    # endregion

    # ========================================================================
    # region 2️⃣ 🖱️ Методы для кнопок
    # ========================================================================
    @allure.step("Нажатие кнопки Galaxy Map")
    def click_galaxy_map(self):
        """Нажимает кнопку карта галактики."""
        self._click(self.galaxy_map_btn, "Galaxy Map")

        return self

    @allure.step("Нажатие кнопки Flight Calc")
    def click_flight_calc(self):
        """Нажимает кнопку Flight Calc."""
        self._click(self.flight_calc_btn, "Flight Calc")

        return self

    @allure.step("Нажатие кнопки CIS Index Table")
    def click_cis_index_table(self):
        """Нажимает кнопку перехода к CIS Index Table."""
        self._click(self.cis_index_table_btn, "CIS Index Table")

        return self

    @allure.step("Нажатие кнопки Mission Control")
    def click_mission_control(self):
        """Нажимает кнопку Mission Control."""
        self._click(self.mission_control_btn, "Mission Control")

        return self

    @allure.step("Нажатие кнопки Cassandra Settings")
    def click_cassandra_settings(self):
        """Нажимает кнопку Cassandra Settings."""
        self._click(self.cassandra_settings_btn, "Cassandra Settings")

        return self

    @allure.step("Нажатие кнопки Log In")
    def click_log_in(self):
        """Нажимает кнопку входа в систему."""
        self._click(self.log_in_btn, "Log In")

        return self

    @allure.step("Нажатие кнопки Sign Up")
    def click_sign_up(self):
        """Нажимает кнопку регистрации нового пользователя."""
        self._click(self.sign_up_btn, "Sign Up")

        return self

    @allure.step("Нажатие кнопки Restore")
    def click_restore(self):
        """Нажимает кнопку восстановления доступа."""
        self._click(self.restore_btn, "Restore")

        return self

    @allure.step("Нажатие кнопки Dashboard")
    def click_dashboard(self):
        """Нажимает кнопку перехода на Dashboard."""
        self._click(self.dashboard_btn, "Dashboard")

        return self

    @allure.step("Нажатие кнопки Star-System")
    def click_star_system(self):
        """Нажимает кнопку звездная система."""
        self._click(self.star_system_btn, "Star System")

        return self

    @allure.step("Обновляем страницу браузера")
    def click_refresh_page(self):
        """
        Обновляет текущую страницу (аналог F5 или Ctrl+R).
        """
        with allure.step("Выполняем refresh страницы"):
            browser.driver.refresh()

        self.wait_for_data_sync(1)
        return self

    @allure.step("Нажатие кнопки 'Назад' в браузере")
    def click_browser_back(self):
        """Нажимает кнопку 'Назад' в браузере для возврата на предыдущую страницу."""
        with allure.step("Выполняем переход на предыдущую страницу"):
            browser.driver.back()

        self.wait_for_data_sync(1)
        return self

    @allure.step("Попытка клика по неактивной кнопке")
    def try_click_disabled_button(self, button_element: Element):
        """
        Проверяет, что кнопка неактивна, и пытается кликнуть.
        """
        with allure.step("Проверяем, что кнопка имеет статус disabled"):
            button_element.should(be.disabled)

        with (
            allure.step(
                "Пытаемся кликнуть (для кастомных элементов клик может пройти без ошибки)"
            ),
            suppress(Exception),
        ):
            button_element.click()

        self.wait_for_data_sync(1)
        return self

    # endregion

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
            raise ValueError(
                "Для одиночного элемента аргумент expected_text обязателен!"
            )

        tag_name = element_or_dict().tag_name.lower()
        is_input = tag_name in ("input", "textarea")

        check_type = "value" if is_input else "text"
        expected = expected_text.strip()

        with allure.step(f"Проверяем {check_type} элемента: '{expected}'"):
            element_or_dict.should(be.visible)

            if is_input:
                element_or_dict.should(have.value(expected))
            else:
                element_or_dict.should(have.text(expected))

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

        element.should(be.visible)

        for expected in expected_texts:
            expected = expected.strip()
            with allure.step(f"Проверяем {check_type} элемента: '{expected}'"):
                if is_input:
                    element.should(have.value(expected))
                else:
                    element.should(have.text(expected))

        return self

    @allure.step("Проверка цвета телеметрии")
    def verify_telemetry_color(
        self, green: bool = False, red: bool = False, blue: bool = False
    ):
        """
        Проверяет цвет всего блока телеметрии [data-wm-id="system-telemetry"].

        Используется на страницах, где телеметрия идёт сплошным текстом:
        - Login Page
        - Registration Page
        - Access Restoration Page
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

        with allure.step(f"Ожидаемый цвет: {color_name} ({expected_color})"):
            self.system_telemetry.should(be.visible)

            script = (
                "return window.getComputedStyle("
                "document.querySelector('[data-wm-id=\"system-telemetry\"]')"
                ").color.replace('rgba(', 'rgb(').replace(', 1)', '');"
            )
            actual_color = browser.driver.execute_script(script)

            assert actual_color == expected_color, (
                f"❌ Цвет телеметрии не совпадает!\n"
                f"   Ожидался: {color_name} ({expected_color})\n"
                f"   Получен: {actual_color}"
            )

        return self

    @allure.step("Проверка цвета текста телеметрии")
    def verify_telemetry_message_color(
        self, green: bool = False, red: bool = False, blue: bool = False
    ):
        """
        Проверяет цвет ТОЛЬКО текста сообщения [data-wm-id="telemetry-message"],
        игнорируя цвет имени Кассандры.

        Используется на страницах, где имя ИИ и сообщение — разные элементы:
        - Dashboard Page
        - CIS Index Table
        - Mission Control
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

        selector = self.telemetry_message_selector

        with allure.step(f"Ожидаемый цвет сообщения: {color_name}"):
            element = browser.element(selector)
            element.should(be.visible)

            script = """ 
                return window.getComputedStyle(arguments[0]).color
                .replace('rgba(', 'rgb(')
                .replace(', 1)', '');
            """
            actual_color = browser.driver.execute_script(script, element())

            assert actual_color == expected_color, (
                f"❌ Цвет сообщения телеметрии не совпадает!\n"
                f"   Ожидался: {color_name} ({expected_color})\n"
                f"   Получен: {actual_color}"
            )

        return self

    @allure.step(
        "Проверка видимости и интерактивного состояния элемента или группы элементов"
    )
    def verify_element_state(
        self,
        element_or_dict: dict[Any, str] | Any,
        expected_state: str | None = None,
    ):
        """
        Проверяет, что элемент виден и имеет заданное интерактивное состояние (enabled/disabled).
        Работает с кнопками, инпутами, селектами, чекбоксами.

        :param element_or_dict: Selene элемент ИЛИ словарь {элемент: состояние}
        :param expected_state: 'enabled' или 'disabled' (по умолчанию 'enabled')
        """
        if isinstance(element_or_dict, dict):
            for el, state in element_or_dict.items():
                self.verify_element_state(el, state)
            return self

        if expected_state is None:
            expected_state = "enabled"

        state_lower = expected_state.lower()

        if state_lower not in ("enabled", "disabled"):
            raise ValueError(
                f"❌ Неизвестное состояние: '{expected_state}'. Используйте: enabled, disabled"
            )

        with allure.step(f"Проверяем видимость и состояние элемента: {state_lower}"):
            element_or_dict.should(be.visible)

            if state_lower == "enabled":
                element_or_dict.should(be.enabled)
            elif state_lower == "disabled":
                element_or_dict.should(be.disabled)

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
        :param element_or_dict: Selene элемент ИЛИ словарь {элемент: состояние}
        :param expected_state: 'visible' или 'hidden' (по умолчанию 'visible')
        """
        if isinstance(element_or_dict, dict):
            for el, state in element_or_dict.items():
                self.verify_element_visibility(el, state)
            return self

        if expected_state is None:
            expected_state = "visible"

        state_lower = expected_state.lower()

        if state_lower not in ("visible", "hidden"):
            raise ValueError(
                f"❌ Неизвестное состояние: '{expected_state}'. Используйте: visible, hidden"
            )

        with allure.step(f"Проверяем видимость элемента: {state_lower}"):
            if state_lower == "visible":
                element_or_dict.should(be.visible)
            elif state_lower == "hidden":
                element_or_dict.should(be.hidden)

        return self

    @allure.step("Проверка видимости списка элементов по тексту")
    def verify_element_visibility_list(
        self,
        elements: Any,
        text_labels: list[str],
        expected_state: str = "visible",
    ):
        """
        Проверяет видимость/скрытость списка элементов, найденных по тексту.
        """
        state_lower = expected_state.lower()

        if state_lower not in ("visible", "hidden"):
            raise ValueError(
                f"❌ Неизвестное состояние: '{expected_state}'. Используйте: visible, hidden"
            )

        with allure.step(
            f"Проверяем видимость {len(text_labels)} элементов: {state_lower}"
        ):
            for label in text_labels:
               
                target = elements.by(have.text(label)).first

                if state_lower == "visible":
                    target.should(be.visible)
                elif state_lower == "hidden":
                    target.should(be.hidden)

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
            browser.driver.execute_script(
                "localStorage.clear(); sessionStorage.clear();"
            )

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
                browser.driver.execute_script(
                    f"{storage_name}.setItem('currentUser', 'broken');"
                )

        return self

    @allure.step("Проверка ключа(ей) в sessionStorage")
    def verify_session_storage_key(self, keys: str | list[str], expected_present: bool = True):
        """Универсальная проверка наличия/отсутствия ключа или списка ключей в sessionStorage.

        Args:
            keys: Имя ключа (str) или список имён (list[str]).
            expected_present: True — ключ(и) должны присутствовать и содержать валидный JSON.
                            False — ключ(и) должны отсутствовать.
        """
        keys_list = [keys] if isinstance(keys, str) else keys

        for key in keys_list:
            state = "присутствует и валиден" if expected_present else "отсутствует"
            with allure.step(f"Проверяем ключ '{key}' (ожидается: {state})"):
                value = browser.driver.execute_script(f"return sessionStorage.getItem('{key}');")

                if expected_present:
                    assert value is not None, (
                        f"Key '{key}' is expected to be present in sessionStorage, but was not found."
                    )   
                    json.loads(value)
                else:
                    assert value is None, (
                        f"Key '{key}' is expected to be absent from sessionStorage, but was found: {value}"
                    )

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

                    registered_users = (
                        json.loads(registered_users_str) if registered_users_str else {}
                    )
                    restored_users = (
                        json.loads(restored_users_str) if restored_users_str else {}
                    )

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
                        assert (
                            current_user_str is not None
                        ), "❌ sessionStorage is empty, although currentUser was expected"
                    else:
                        assert (
                            current_user_str is None
                        ), f"❌ sessionStorage is not empty: {current_user_str}"

            return self

        callsign_upper = expected_callsign.upper()
        state_word = "присутствует" if should_exist else "отсутствует"

        if check_local:
            with allure.step(
                f"Проверяем {state_word} '{callsign_upper}' в localStorage"
            ):
                registered_users_str = browser.driver.execute_script(
                    "return localStorage.getItem('registeredUsers');"
                )
                registered_users = (
                    json.loads(registered_users_str) if registered_users_str else {}
                )

                restored_users_str = browser.driver.execute_script(
                    "return localStorage.getItem('restoredUsers');"
                )
                restored_users = (
                    json.loads(restored_users_str) if restored_users_str else {}
                )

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
            with allure.step(
                f"Проверяем {state_word} '{callsign_upper}' в sessionStorage"
            ):
                current_user_str = browser.driver.execute_script(
                    "return sessionStorage.getItem('currentUser');"
                )

                if should_exist:
                    assert (
                        current_user_str is not None
                    ), "❌ Key 'currentUser' is missing in sessionStorage"
                    current_user = json.loads(current_user_str)

                    actual_callsign = current_user.get("callsign", "").upper()
                    assert (
                        actual_callsign == callsign_upper
                    ), f"❌ Expected callsign '{callsign_upper}', got '{actual_callsign}'"
                else:
                    if current_user_str is not None:
                        current_user = json.loads(current_user_str)
                        actual_callsign = current_user.get("callsign", "").upper()
                        assert (
                            actual_callsign != callsign_upper
                        ), f"❌ User '{callsign_upper}' is still active in sessionStorage"

        return self

    # endregion

    # ========================================================================
    # region 5️⃣ 🛠️ СЛУЖЕБНЫЕ МЕТОДЫ
    # ========================================================================
    @allure.step("Пропуск анимации аплинка и обновление страницы")
    def fast_forward_uplink(self):
        """
        Мгновенно пропускает анимацию аплинка через sessionStorage
        и обновляет страницу для применения состояния.
    
        Идеально для вставки в фикстуру перед тестами других страниц.
        """
        with allure.step("Устанавливаем uplinkCompleted=true в sessionStorage"):
            browser.driver.execute_script(
                "sessionStorage.setItem('uplinkCompleted', 'true');"
            )
    
        with allure.step("Обновляем страницу"):
            self.click_refresh_page()

        return self

    @allure.step("Ожидание синхронизации данных")
    def wait_for_data_sync(self, seconds: float = 1.0):
        """
        Ожидание синхронизации данных и отрисовки UI.
        Используется для стабилизации состояния перед проверками.
        """
        with allure.step(f"Ждем {seconds} сек."):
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
            btn = browser.element(f'[data-wm-id="{button_id_or_dict}"]')
            btn.should(be.visible)

            actual_text = btn.get(query.text)

            assert expected_text in actual_text, (
                f"❌ Text of button {button_id_or_dict} does not match!\n"
                f"   Expected substring: '{expected_text}'\n"
                f"   Actual text: '{actual_text}'"
            )

        return self

    @allure.step("Проверка ограничения максимальной длины поля")
    def verify_max_length(self, element, max_length: int, char: str = "A"):
        """Универсальный метод проверки maxlength."""
        with allure.step(f"Проверка лимита: {max_length} символов"):
            element.clear()
            element.type(char * max_length)

            current_value = element().get_attribute("value") or ""
            assert len(current_value) == max_length, (
                f"❌ Length mismatch before extra char!\n"
                f"   Expected: {max_length}\n"
                f"   Actual: {len(current_value)}"
            )

            try:
                element.type(char)
            except WebDriverException:
                pass

            final_value = element().get_attribute("value") or ""
            assert len(final_value) == max_length, (
                f"❌ Max length limit failed! Extra character was added.\n"
                f"   Expected: {max_length}\n"
                f"   Actual: {len(final_value)}"
            )

        return self

    @allure.step(
        "Проверяем состояние поля: пустое и (только для чтения / редактируемое)"
    )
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

        if is_readonly is None:
            raise ValueError("Для одиночного элемента аргумент is_readonly обязателен!")

        state_desc = "readonly" if is_readonly else "editable"

        with allure.step(f"Поле должно быть пустым и {state_desc}"):
            element_or_dict.should(have.value(""))

            if is_readonly:
                element_or_dict.should(have.attribute("readonly"))
            else:
                element_or_dict.should(have.no.attribute("readonly"))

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
        :param element_or_dict: Selene элемент ИЛИ словарь {элемент: ожидаемое значение}
        :param attr_name: Имя атрибута (например, 'class', 'href', 'data-state')
        :param expected_value: Ожидаемое значение атрибута.
        """
        if isinstance(element_or_dict, dict):
            for el, value in element_or_dict.items():
                self.verify_attribute(el, attr_name, value)
            return self

        if expected_value is None:
            raise ValueError(
                "Для одиночного элемента аргумент expected_value обязателен!"
            )

        with allure.step(f"Проверяем атрибут '{attr_name}' == '{expected_value}'"):
            element_or_dict.should(have.attribute(attr_name).value(expected_value))  # type: ignore[attr-defined]

        return self

    @allure.step("Проверка CSS-эффектов при ховере")
    def verify_hover_effects(self, element, name, expected_scale=1.15, tolerance=0.2):
        """
        Наводит курсор на элемент и проверяет CSS-эффекты (transform и border-color).

        :param element: Элемент (кнопка)
        :param name: Название элемента для логов (например, "Sun")
        :param expected_scale: Ожидаемое значение scale (по умолчанию 1.15)
        :param tolerance: Допуск для scale (по умолчанию 0.2)
        """
        with allure.step(
            f"Наводим курсор на '{name}' и получаем computed CSS-свойства"
        ):
            element.should(be.visible)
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

            allure.attach(f"transform = {transform}", name="CSS Transform")
            allure.attach(f"border-color = {border_color}", name="CSS Border Color")

            matrix_match = re.search(r"matrix\(([\d.]+)", transform)
            assert (
                matrix_match
            ), f"❌ Не удалось извлечь значение из transform: {transform}"

            scale_value = float(matrix_match.group(1))

            assert abs(scale_value - expected_scale) <= tolerance, (
                f"❌ Ошибка transform для '{name}'!\n"
                f"Ожидалось: scale({expected_scale}) ± {tolerance}\n"
                f"Получено:  scale({scale_value})"
            )

            assert (
                "77" in border_color and "166" in border_color and "255" in border_color
            ), (
                f"❌ Ошибка border-color для '{name}'!\n"
                f"Ожидалось: rgba(77, 166, 255, 1)\n"
                f"Получено:  {border_color}"
            )

        return self

    @allure.step("Проверка CSS цвета элемента")
    def verify_element_color(
        self,
        element_or_dict: dict[Any, str] | Any,
        color_name: str | None = None,
        check_color: bool = False,
        check_border: bool = False,
        check_background: bool = False,
    ):
        """
        Универсальная проверка CSS цвета элемента.

        :param element_or_dict: Selene элемент ИЛИ словарь {элемент: название цвета}
        :param color_name: Название цвета (обязателен, если передан один элемент)
        :param check_color: Проверять свойство 'color'
        :param check_border: Проверять свойство 'border-color'
        :param check_background: Проверять свойство 'background-color'
        """
        if isinstance(element_or_dict, dict):
            for el, color in element_or_dict.items():
                self.verify_element_color(
                    el, color, check_color, check_border, check_background
                )
            return self

        if color_name is None:
            raise ValueError(
                "❌ Для одиночного элемента аргумент color_name обязателен!"
            )

        color_map = {
            "green": "rgba(46, 204, 113, 1)",
            "yellow": "rgba(241, 196, 15, 1)",
            "red": "rgba(231, 76, 60, 1)",
            "bright_red": "rgba(255, 77, 77, 0.8)",
            "gray": "rgba(127, 140, 141, 1)",
            "gold": "rgba(255, 215, 0, 0.8)",
            "blue": "rgba(77, 166, 255, 0.8)",
        }

        expected_rgb = color_map.get(color_name.lower())
        assert expected_rgb is not None, f"❌ Неизвестный цвет: '{color_name}'."

        assert any(
            [check_color, check_border, check_background]
        ), "❌ Ошибка вызова метода: передайте хотя бы один флаг True."

        with allure.step(f"Ожидаемый цвет: {color_name} ({expected_rgb})"):
            if check_color:
                element_or_dict.should(have.css_property("color", expected_rgb))

            if check_border:
                element_or_dict.should(have.css_property("border-color", expected_rgb))

            if check_background:
                element_or_dict.should(
                    have.css_property("background-color", expected_rgb)
                )

        return self

    # endregion

    # ========================================================================
    # region 7️⃣ 🔒 ПРИВАТНЫЕ МЕТОДЫ
    # ========================================================================
    def _click(self, element: Element, element_name: str):
        """
        Вспомогательный метод для клика по элементу с логированием в Allure.
        Явно ждет, пока элемент станет кликабельным (видимым, активным, готовым к клику).
        """
        with allure.step(f"Клик по элементу: {element_name}"):
            element.should(be.clickable)
            element.click()

    # endregion
