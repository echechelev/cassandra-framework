import re

import allure
from selene import be, browser, have
from selenium.webdriver.common.by import By

from pages.core import CorePage
from tests import data


class FlightCalcPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # URL
    PATH = data.FLIGHT_CALC_URL

    # Поля
    dep_system_select = browser.element('[data-wm-id="dep-system-select"]')
    dep_planet_select = browser.element('[data-wm-id="dep-planet-select"]')
    arr_system_select = browser.element('[data-wm-id="arr-system-select"]')
    arr_planet_select = browser.element('[data-wm-id="arr-planet-select"]')

    # Кнопки выбора кораблей
    ship_voyager_btn = browser.element('[data-wm-id="ship-voyager-btn"]')
    ship_parker_btn = browser.element('[data-wm-id="ship-parker-btn"]')
    ship_light_btn = browser.element('[data-wm-id="ship-light-btn"]')
    ship_warp_btn = browser.element('[data-wm-id="ship-warp-btn"]')

    # Кнопки управления калькулятором
    start_btn = browser.element('[data-wm-id="start-btn"]')
    info_btn = browser.element('[data-wm-id="info-btn"]')
    clear_btn = browser.element('[data-wm-id="clear-btn"]')

    # Модальные окна
    alert_modal = browser.element('[data-wm-id="alert-modal"]')
    info_modal = browser.element('[data-wm-id="info-modal"]')
    warning_modal = browser.element('[data-wm-id="warning-modal"]')

    # Окно результата
    result_time = browser.element('[data-wm-id="result-time"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("Открытие страницы калькулятора полетов")
    def open(self) -> "FlightCalcPage":
        """Открывает страницу калькулятора полетов и проверяет её загрузку."""
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.FLIGHT_CALC_URL)
            self.start_btn.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ ⌨️ ЗАПОЛНЕНИЕ ПОЛЕЙ
    # ========================================================================

    @allure.step("Выбор системы отправления")
    def select_dep_system(self, system_name: str):
        """Выбирает звёздную систему отправления из выпадающего списка."""
        with allure.step("Кликаем по полю Dep System и ждём загрузки опций"):
            self._click(self.dep_system_select, "Dep System")
            self.dep_system_select.element('option[value="sol"]').should(be.visible)

        with allure.step(f"Выбираем систему: {system_name}"):
            option = self.dep_system_select.element(f'option[value="{system_name}"]')
            self._click(option, f"Option {system_name}")

            browser.element("body").click()
            self.dep_system_select.should(have.value(system_name))

        return self

    @allure.step("Выбор планеты отправления")
    def select_dep_planet(self, planet_name: str):
        """Выбирает планету отправления из выпадающего списка."""
        with allure.step("Кликаем по полю Dep Planet и ждём загрузки опций"):
            self._click(self.dep_planet_select, "Dep Planet")
            self.dep_planet_select.element('option[value=""]').should(be.visible)

        with allure.step(f"Выбираем планету: {planet_name}"):
            option = self.dep_planet_select.element(f'option[value="{planet_name}"]')
            self._click(option, f"Option {planet_name}")

            browser.element("body").click()
            self.dep_planet_select.should(have.value(planet_name))

        return self

    @allure.step("Выбор системы прибытия")
    def select_arr_system(self, system_name: str):
        """Выбирает звёздную систему прибытия из выпадающего списка."""
        with allure.step("Кликаем по полю Arr System и ждём загрузки опций"):
            self._click(self.arr_system_select, "Arr System")
            self.arr_system_select.element('option[value="sol"]').should(be.visible)

        with allure.step(f"Выбираем систему: {system_name}"):
            option = self.arr_system_select.element(f'option[value="{system_name}"]')
            self._click(option, f"Option {system_name}")

            browser.element("body").click()
            self.arr_system_select.should(have.value(system_name))

        return self

    @allure.step("Выбор планеты прибытия")
    def select_arr_planet(self, planet_name: str):
        """Выбирает планету прибытия из выпадающего списка."""
        with allure.step("Кликаем по полю Arr Planet и ждём загрузки опций"):
            self._click(self.arr_planet_select, "Arr Planet")
            self.arr_planet_select.element('option[value=""]').should(be.visible)

        with allure.step(f"Выбираем планету: {planet_name}"):
            option = self.arr_planet_select.element(f'option[value="{planet_name}"]')
            self._click(option, f"Option {planet_name}")

            browser.element("body").click()
            self.arr_planet_select.should(have.value(planet_name))

        return self

    @allure.step("Выбор класса корабля")
    def select_ship(
        self,
        voyager: bool = False,
        parker: bool = False,
        light: bool = False,
        warp: bool = False,
    ):
        """Нажимает на одну из кнопок выбора класса корабля.

        Args:
            voyager: Нажать кнопку Voyager (16 km/s).
            parker: Нажать кнопку Parker Probe (197 km/s).
            light: Нажать кнопку Light Drive (0.1 c).
            warp: Нажать кнопку Warp Drive (0.5 c).
        """
        ship_buttons = {
            "Voyager": (self.ship_voyager_btn, voyager),
            "Parker Probe": (self.ship_parker_btn, parker),
            "Light Drive": (self.ship_light_btn, light),
            "Warp Drive": (self.ship_warp_btn, warp),
        }

        selected = [
            name for name, (_, is_selected) in ship_buttons.items() if is_selected
        ]

        with allure.step(
            f"Выбираем класс корабля: {selected if selected else 'НЕ УКАЗАН'}"
        ):
            assert len(selected) == 1, (
                f"Выбрано {len(selected)} классов корабля: {selected}. "
                "Необходимо передать True ровно в один аргумент."
            )

            ship_name = selected[0]
            locator, _ = ship_buttons[ship_name]
            locator.click()

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🖱️ Методы для кнопок
    # ========================================================================
    @allure.step("Нажатие кнопки Start")
    def click_start_calc(self):
        """Нажимает кнопку запуска расчёта времени полёта."""
        with allure.step("Кликаем по кнопке Start"):
            self._click(self.start_btn, "Start")

        return self

    @allure.step("Нажатие кнопки Info")
    def click_info(self):
        """Нажимает кнопку информационной модалки."""
        with allure.step("Кликаем по кнопке Info"):
            self._click(self.info_btn, "Info")

        return self

    @allure.step("Нажатие кнопки Clear")
    def click_clear(self):
        """Нажимает кнопку очистки полей."""
        with allure.step("Кликаем по кнопке Clear"):
            self._click(self.clear_btn, "Clear")

        return self

    # endregion

    # ========================================================================
    # region 4️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка заполнения списка планет отправления")
    def verify_dep_planets_populated(
        self,
        system_id: str,
        expected_planet_id: str | None = None,
        unexpected_planet_ids: list[str] | None = None,
    ):
        """Проверяет наличие и/или отсутствие конкретных планет в селекте отправления.

        Args:
            system_id: ID системы (для логирования).
            expected_planet_id: ID планеты, которая ДОЛЖНА быть в списке (опционально).
            unexpected_planet_ids: Список ID планет, которых НЕ ДОЛЖНО быть в списке (опционально).
        """
        with allure.step(
            f"Проверяем корректность списка планет для системы '{system_id}'"
        ):
            if expected_planet_id:
                with allure.step(f"Ожидаем наличие планеты: {expected_planet_id}"):
                    self.dep_planet_select.element(
                        f'option[value="{expected_planet_id}"]'
                    ).should(be.present)

            if unexpected_planet_ids:
                for planet_id in unexpected_planet_ids:
                    with allure.step(f"Ожидаем отсутствие планеты: {planet_id}"):
                        self.dep_planet_select.element(
                            f'option[value="{planet_id}"]'
                        ).should(be.absent)

        return self

    @allure.step("Проверка заполнения списка планет прибытия")
    def verify_arr_planets_populated(
        self,
        system_id: str,
        expected_planet_id: str | None = None,
        unexpected_planet_ids: list[str] | None = None,
    ):
        """Проверяет наличие и/или отсутствие конкретных планет в селекте прибытия.

        Args:
            system_id: ID системы (для логирования).
            expected_planet_id: ID планеты, которая ДОЛЖНА быть в списке (опционально).
            unexpected_planet_ids: Список ID планет, которых НЕ ДОЛЖНО быть в списке (опционально).
        """
        with allure.step(
            f"Проверяем корректность списка планет для системы '{system_id}' в Arr Planet"
        ):
            if expected_planet_id:
                with allure.step(f"Ожидаем наличие планеты: {expected_planet_id}"):
                    self.arr_planet_select.element(
                        f'option[value="{expected_planet_id}"]'
                    ).should(be.present)

            if unexpected_planet_ids:
                for planet_id in unexpected_planet_ids:
                    with allure.step(f"Ожидаем отсутствие планеты: {planet_id}"):
                        self.arr_planet_select.element(
                            f'option[value="{planet_id}"]'
                        ).should(be.absent)

        return self

    @allure.step("Проверка успешного сброса формы")
    def verify_form_cleared(self):
        """Проверяет, что все поля формы вернулись к дефолтному состоянию после сброса."""
        with allure.step("Проверяем, что все селекты сброшены к дефолтным значениям"):
            default_system_text = "— Select System —"
            default_planet_text = "— Select Planet —"

            fields_to_check = [
                (self.dep_system_select, default_system_text),
                (self.dep_planet_select, default_planet_text),
                (self.arr_system_select, default_system_text),
                (self.arr_planet_select, default_planet_text),
            ]

            for select_element, expected_text in fields_to_check:
                select_element.element("option:checked").should(
                    have.text(expected_text)
                )

        return self

    @allure.step("Проверка сброса выбора корабля")
    def verify_ship_selection_cleared(self):
        """Проверяет, что все кнопки выбора корабля отжаты после сброса формы."""
        with allure.step("Проверяем, что все кнопки кораблей отжаты"):
            active_count = browser.driver.execute_script(
                "return document.querySelectorAll('.ship-option.active').length"
            )
            assert (
                active_count == 0
            ), f"Найдено {active_count} активных кнопок кораблей!"

        return self

    @allure.step("Проверка времени полета")
    def verify_flight_time(self, years: int, months: int, days: int):
        """Проверяет время полета, извлекая только цифры и игнорируя склонения слов."""
        with allure.step(f"Ожидаем время: {years} лет, {months} мес, {days} дней"):
            self.result_time.should(be.visible)

            actual_text = browser.driver.find_element(By.ID, "result-time").text

            numbers = re.findall(r"\d+", actual_text)
            assert (
                len(numbers) == 3
            ), f"В тексте '{actual_text}' найдено {len(numbers)} чисел вместо 3."

            assert (
                int(numbers[0]) == years
            ), f"Несовпадение лет: ожидалось {years}, получено {numbers[0]}"
            assert (
                int(numbers[1]) == months
            ), f"Несовпадение месяцев: ожидалось {months}, получено {numbers[1]}"
            assert (
                int(numbers[2]) == days
            ), f"Несовпадение дней: ожидалось {days}, получено {numbers[2]}"

        return self

    # endregion

    # ========================================================================
    # region 4️⃣ 🛠️ ХЕЛПЕРЫ
    # ========================================================================

    @allure.step("Заполнение секций отправления и прилета")
    def fill_systems_and_planets(
        self,
        dep_system: str,
        dep_planet: str,
        arr_system: str,
        arr_planet: str,
    ):
        """Заполняет секции отправления и прилета

        Args:
            dep_system - система отправления.
            dep_planet - планета отправления.
            arr_system - система прибытия.
            arr_planet - планета прибытия.
        """

        self.select_dep_system(system_name=dep_system)
        self.select_dep_planet(planet_name=dep_planet)
        self.select_arr_system(system_name=arr_system)
        self.select_arr_planet(planet_name=arr_planet)

        return self

    # endregion
