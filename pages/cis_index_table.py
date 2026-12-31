import allure
from selene import be, browser, have
from selenium.common.exceptions import (
    TimeoutException,
)
from selenium.webdriver.common.by import By

from pages.core import CorePage
from tests import data


class CisIndexTablePage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # URL
    PATH = data.CIS_INDEX_TABLE_URL

    # Основные кнопки
    add_planet_btn = browser.element('[data-wm-id="btn-add"]')
    analyze_cis_btn = browser.element('[data-wm-id="btn-scan"]')
    clear_all_btn = browser.element('[data-wm-id="btn-clear"]')
    index_info_btn = browser.element('[data-wm-id="btn-scan-info"]')
    cis_formula_btn = browser.element('[data-wm-id="cis-formula-btn"]')

    # Общие локаторы
    toast_message = browser.element('[data-wm-id="toast-message"]')
    planet_labels = browser.all(".planet-name-label")
    archive_planet_names = browser.all(".archive-list .planet-name")
    archive_list = browser.element('[data-wm-id="archive-list"]')

    # Таблица сканирования
    cis_result = browser.element('[data-wm-id="cis-result"]')
    cis_score = browser.element('[data-wm-id="cis-score"]')
    cis_status = browser.element('[data-wm-id="cis-status-badge"]')
    scanner_empty = browser.element('[data-wm-id="scanner-empty"]')
    scanner_active = browser.element('[data-wm-id="scanner-active"]')
    scan_planet_name = browser.element('[data-wm-id="scan-planet-name"]')

    # Модалка форммулы расчетов CIS
    cis_formula_modal = browser.element('[data-wm-id="cis-formula-modal"]')
    cis_formula_list = browser.element('[data-wm-id="scan-info-list"]')
    cis_close_modal_formula_btn = browser.element('[data-wm-id="btn-close-cis-formula"]')
    cis_cancel_modal_formula_btn = browser.element('[data-wm-id="btn-cancel-cis-formula"]')

    # Модалка подтверждения удаления
    confirm_delete_modal = browser.element('[data-wm-id="confirm-delete-title"]')
    delete_confirm_clear_all_modal = browser.element('[data-wm-id="confirm-delete-modal"]')
    delete_confirm_delete_modal = browser.element('[data-wm-id="confirm-delete-overlay"]')
    delete_all_modal_close_btn = browser.element('[data-wm-id="btn-close-confirm-delete"]')
    delete_all_modal_cancel_btn = browser.element('[data-wm-id="btn-cancel-delete"]')
    delete_all_modal_confirm_delete_btn = browser.element('[data-wm-id="btn-confirm-delete"]')

    # Модалка выбора планет
    planet_selector_modal = browser.element('[data-wm-id="planet-selector-modal"]')
    add_modal_close_btn = browser.element('[data-wm-id="btn-close-modal"]')
    add_modal_cancel_btn = browser.element('[data-wm-id="btn-cancel"]')

    # Модалка окна скан инфо
    scan_info_modal = browser.element('[data-wm-id="scan-info-modal"]')
    scan_modal_close_btn = browser.element('[data-wm-id="btn-close-scan-info"]')
    scan_modal_cancel_btn = browser.element('[data-wm-id="btn-cancel-info"]')

    # Модалка детали
    details_modal = browser.element('[data-wm-id="details-modal"]')
    details_modal_close_btn = browser.element('[data-wm-id="btn-close-details"]')
    details_modal_cancel_btn = browser.element('[data-wm-id="btn-cancel-details"]')
    details_planet_name = browser.element('[data-wm-id="details-planet-name"]')
    details_description = browser.element('[data-wm-id="details-description"]')
    details_warning = browser.element('[data-wm-id="details-warning"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("Открытие страницы расчета индекса CIS")
    def open(self):
        """Открывает страницу расчета индекса и проверяет её загрузку.

        Returns:
            self: Экземпляр Cis Index Table page для chaining-а методов.
        """
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.CIS_INDEX_TABLE_URL)
            self.add_planet_btn.should(be.visible)

        return self

    #endregion

    # ========================================================================
    # region 2️⃣ 🖱️ Методы для кнопок 
    # ========================================================================

    @allure.step("Нажатие кнопки Add planet")
    def click_add_planet(self, expected_error_message: str | None = None):
        """
        Нажимает кнопку добавить планету.
        Если передан expected_error_message, проверяет появление ошибки (Toast).
        Иначе ожидает появления модального окна выбора планеты.

        Args:
            expected_error_message: Ожидаемый текст ошибки (если ожидается ошибка, например, дубликата).
        """
        with allure.step("Кликаем по кнопке Add planet"):
            self._click(self.add_planet_btn, "Add planet")

        if expected_error_message:
            with allure.step(f"Проверяем появление ошибки: '{expected_error_message}'"):
                self.toast_message.should(have.text(expected_error_message))
        else:
            with allure.step("Ожидаем появление модального окна выбора планеты"):
                self.planet_selector_modal.should(be.visible)

        return self

    @allure.step("Нажатие кнопки Analyze CIS")
    def click_analyze_cis(self, wait_for_completion: bool = True):
        """
        Проверяет, что кнопка Analyze CIS активна, кликает по ней.
        Если wait_for_completion=True, ожидает завершения расчета (появление блока CIS Result)
        и делает паузу для сохранения записи в архив.

        Args:
            wait_for_completion: Ожидать ли появления блока CIS Result после клика.
        """
        with allure.step("Кликаем по кнопке Analyze CIS"):
            self._click(self.analyze_cis_btn, "Analyze CIS")

        if wait_for_completion:
            with allure.step("Ожидаем завершения расчета (появление CIS Result)"):
                self.cis_result.with_(timeout=10).should(be.visible).should(
                    have.text(data.CIS_INDEX_TEXT)
                )

            with allure.step("Ожидание 3 сек. для сохранения записи в архив"):
                self.wait_for_data_sync(3)

        return self

    @allure.step("Нажатие кнопки Index info и ожидание модалки")
    def click_index_info(self):
        """
        Нажимает кнопку открытия модального окна информации
        и ожидает появления модалки Scan Info.
        """
        with allure.step("Кликаем по кнопке Index info"):
            self._click(self.index_info_btn, "Index info")

        with allure.step("Ожидаем появление модального окна Scan Info"):
            self.scan_info_modal.should(be.visible)

        return self

    @allure.step("Закрытие модалки добавления планеты")
    def close_add_planet_modal(
        self,
        click_cross: bool = False,
        click_cancel: bool = False,
    ):
        """
        Закрывает модалку выбора планеты одним из доступных способов.

        Args:
            click_cross: Клик по крестику (modal_close_btn).
            click_cancel: Клик по кнопке отмены (modal_cancel_btn).
        """
        if sum([click_cross, click_cancel]) != 1:
            raise ValueError(
                "❌ Must specify exactly one close method (cross or cancel)."
            )

        if click_cross:
            with allure.step("Закрываем модалку кликом по крестику"):
                self._click(self.add_modal_close_btn, "Cross")

        elif click_cancel:
            with allure.step("Закрываем модалку кликом по кнопке Cancel"):
                self._click(self.add_modal_cancel_btn, "Cancel")

        return self

    @allure.step("Закрытие модалки скан инфо")
    def close_index_info_modal(
        self,
        click_cross: bool = False,
        click_cancel: bool = False,
    ):
        """
        Закрывает модалку информации параметров одним из доступных способов.

        Args:
            click_cross: Клик по крестику (modal_close_btn).
            click_cancel: Клик по кнопке отмены (modal_cancel_btn).
        """
        if sum([click_cross, click_cancel]) != 1:
            raise ValueError(
                "❌ Must specify exactly one close method (cross or cancel)."
            )

        if click_cross:
            with allure.step("Закрываем модалку кликом по крестику"):
                self._click(self.scan_modal_close_btn, "Cross")

        elif click_cancel:
            with allure.step("Закрываем модалку кликом по кнопке Cancel"):
                self._click(self.scan_modal_cancel_btn, "Cancel")

        return self

    @allure.step("Закрытие модалки подтверждения удаления")
    def close_delete_confirmation_modal(
        self, click_cross: bool = False, click_cancel: bool = False
    ):
        """
        Универсальное закрытие модалок подтверждения удаления
        (например, 'Удалить все' или 'Удалить запись из архива').
        Локаторы кнопок идентичны, поэтому используем один метод.

        Args:
            click_cross: Клик по крестику.
            click_cancel: Клик по кнопке отмены.
        """
        if sum([click_cross, click_cancel]) != 1:
            raise ValueError(
                "❌ Must specify exactly one close method (cross or cancel)."
            )

        if click_cross:
            with allure.step("Закрываем модалку удаления кликом по крестику"):
                self._click(self.delete_all_modal_close_btn, "Cross")

        elif click_cancel:
            with allure.step("Закрываем модалку удаления кликом по кнопке Cancel"):
                self._click(self.delete_all_modal_cancel_btn, "Cancel")

        return self

    @allure.step("Нажатие кнопки Clear all и ожидание модалки")
    def click_clear_all(self):
        """
        Нажимает кнопку 'Clear all'
        и ожидает появления модалки подтверждения удаления.
        """
        with allure.step("Кликаем по кнопке Clear all"):
            self._click(self.clear_all_btn, "Clear all")

        with allure.step("Ожидаем появление модального окна Delete clear all"):
            self.delete_confirm_clear_all_modal.should(be.visible)

        return self

    @allure.step("Закрытие модалки 'Детали'")
    def close_details_modal(
        self, click_cross: bool = False, click_cancel: bool = False
    ):
        """
        Закрытие модалки 'Детали' (Details) одним из доступных способов.

        Args:
            click_cross: Клик по крестику.
            click_cancel: Клик по кнопке отмены.
        """
        if sum([click_cross, click_cancel]) != 1:
            raise ValueError(
                "❌ Must specify exactly one close method (cross or cancel)."
            )

        if click_cross:
            with allure.step("Закрываем модалку 'Детали' кликом по крестику"):
                self._click(self.details_modal_close_btn, "Cross")

        elif click_cancel:
            with allure.step("Закрываем модалку 'Детали' кликом по кнопке Cancel"):
                self._click(self.details_modal_cancel_btn, "Cancel")

        return self

    @allure.step("Нажатие кнопки DETAILS и ожидание модалки")
    def click_details_for_planet(self, planet_name: str):
        """
        Кликает по кнопке Details для конкретной планеты в архиве
        и ожидает появление модалки. Ищет кнопку по атрибуту data-planet.
        """
        with allure.step(f"Кликаем по кнопке DETAILS для планеты '{planet_name}'"):
            details_btn = browser.element(f'.action-btn[data-planet="{planet_name}"]')
            self._click(details_btn, f"Details for {planet_name}")

        with allure.step("Ожидаем появление модалки DETAILS"):
            self.details_modal.should(be.visible)

        return self

    @allure.step("Нажатие кнопки DELETE и ожидание модалки подтверждения удаления")
    def click_delete_for_planet(self, planet_name: str):
        """
        Кликает по кнопке DELETE для конкретной планеты в архиве
        и ожидает появление модалки удаления.
        Ищет кнопку по атрибуту data-planet.
        """
        with allure.step(f"Кликаем по кнопке DELETE для планеты '{planet_name}'"):
            delete_btn = browser.element(f'.delete-btn[data-planet="{planet_name}"]')
            self._click(delete_btn, f"Delete for {planet_name}")

        with allure.step("Ожидаем появление модалки подтверждения удаления"):
            self.delete_confirm_delete_modal.should(be.visible)

        return self

    @allure.step("Подтверждение удаления и ожидание закрытия модалки")
    def click_confirm_delete(
        self, delete_modal: bool = False, clear_all_modal: bool = False
    ):
        """
        Кликает по кнопке подтверждения удаления (DELETE/CLEAR ALL)
        и ожидает закрытия соответствующей модалки.

        Args:
            delete_modal: Ожидать закрытие модалки удаления одной записи (delete_confirm_delete_modal).
            clear_all_modal: Ожидать закрытие модалки очистки всего архива (delete_confirm_clear_all_modal)
        """
        if sum([delete_modal, clear_all_modal]) != 1:
            raise ValueError(
                "❌ Must specify exactly one modal type (delete_modal or clear_all_modal)."
            )

        with allure.step("Кликаем по кнопке подтверждения удаления"):
            self._click(self.delete_all_modal_confirm_delete_btn, "Confirm Delete")

        if delete_modal:
            with allure.step("Ожидаем закрытие модалки удаления записи"):
                self.delete_confirm_delete_modal.should(be.hidden)

        elif clear_all_modal:
            with allure.step("Ожидаем закрытие модалки очистки всего архива"):
                self.delete_confirm_clear_all_modal.should(be.hidden)

        self.wait_for_data_sync(1)

        return self

    @allure.step("Нажатие кнопки CIS FORMULA и ожидание модалки")
    def click_cis_formula(self):
        """
        Нажимает кнопку открытия модального окна методологии расчета CIS
        и ожидает появления модалки CIS Formula.
        """
        with allure.step("Кликаем по кнопке CIS FORMULA"):
            self._click(self.cis_formula_btn, "CIS FORMULA")

        with allure.step("Ожидаем появление модального окна CIS Formula"):
            self.cis_formula_modal.should(be.visible)

        return self

    @allure.step("Закрытие модалки CIS Formula")
    def close_cis_formula_modal(
        self,
        click_cross: bool = False,
        click_cancel: bool = False,
    ):
        """
        Закрывает модалку формулы CIS одним из доступных способов.

        Args:
            click_cross: Клик по крестику (cis_close_modal_formula_btn).
            click_cancel: Клик по кнопке отмены (cis_cancel_modal_formula_btn).
        """
        if sum([click_cross, click_cancel]) != 1:
            raise ValueError(
                "❌ Необходимо указать ровно один способ закрытия (крестик или отмена)."
            )

        if click_cross:
            with allure.step("Закрываем модалку кликом по крестику"):
                self._click(self.cis_close_modal_formula_btn, "Cross")

        elif click_cancel:
            with allure.step("Закрываем модалку кликом по кнопке Cancel"):
                self._click(self.cis_cancel_modal_formula_btn, "Cancel")

        return self

    #endregion

    # ========================================================================
    # region 3️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка наличия или отсутствия планеты в архиве")
    def verify_planet_in_archive(
        self,
        planet_name_or_list: list[str] | str,
        should_exist: bool = True,
    ):
        """
        Проверяет, что планета (или список планет) есть или нет в архиве.
    
        Args:
            planet_name_or_list: Имя планеты (str) или список имен (list[str]).
            should_exist: Если True - проверяет наличие (по умолчанию). 
                        Если False - проверяет отсутствие.
        """
        if isinstance(planet_name_or_list, list):
            for name in planet_name_or_list:
                self.verify_planet_in_archive(name, should_exist)
            return self

        state_word = "наличия" if should_exist else "отсутствия"
    
        with allure.step(f"Проверяем {state_word} планеты '{planet_name_or_list}' в архиве"):
            target_planet = self.archive_planet_names.element_by(have.text(planet_name_or_list))

            if should_exist:
                target_planet.should(be.visible)
            else:
                target_planet.should(be.hidden)

        return self
   
    @allure.step("Полная валидация результатов расчета CIS")
    def validate_complete_cis_calculation(
        self, 
        expected_score: str, 
        expected_status: str | None = None,  
        expected_params: dict | None = None  
    ):
        """
        Комплексная проверка результатов сканирования.
        Итоговый процент обязателен. Статус и параметры - опциональны.
        """
   
        with allure.step(f"Проверяем итоговый CIS Score: {expected_score}"):
            self.verify_text(self.cis_score, expected_score)

        if expected_status is not None:
            with allure.step(f"Проверяем статус сканирования: {expected_status}"):
                self.verify_text(self.cis_status, expected_status)

        if expected_params is not None:
            for param_name, expected_value in expected_params.items():
                with allure.step(f"Проверяем параметр '{param_name}': {expected_value}%"):
                    param_element = self.get_scan_parameter_element(param_name)
                    self.verify_text(param_element, expected_value)

        return self

    @allure.step("Проверка цвета полосы параметра (solid color)")
    def verify_param_bar_color(
        self,
        param_name_or_dict: dict[str, str] | str,
        expected_rgb: str | None = None,
    ):
        """
        Проверяет цвет полосы .param-bar через JS.
        Учитывает, что цвет может быть задан через background-image (градиент), 
        box-shadow или background-color.
        :param param_name_or_dict: Имя параметра (str) ИЛИ словарь {имя: rgb}
        :param expected_rgb: Ожидаемый RGB цвет (обязателен, если передано одно имя)
        """

        if isinstance(param_name_or_dict, dict):
            for name, rgb in param_name_or_dict.items():
                self.verify_param_bar_color(name, rgb)
            return self

        if expected_rgb is None:
            raise ValueError("Для одиночного параметра аргумент expected_rgb обязателен!")

        param_key = param_name_or_dict.lower().replace(" ", "_")
        
        param_bar = browser.element(f"div[data-param-key='{param_key}'] .param-bar")
        
        try:
            param_bar.should(be.visible)
        except TimeoutException:
            raise AssertionError(
                f"❌ Parameter bar for '{param_name_or_dict}' is not visible!\n"
                f"   Selector: div[data-param-key='{param_key}'] .param-bar"
            )

        script = f"""
            const el = document.querySelector("div[data-param-key='{param_key}'] .param-bar");
            if (!el) return 'ELEMENT_NOT_FOUND';

            // 1. Проверяем background-image (так как часто используется linear-gradient)
            let bgImage = window.getComputedStyle(el).getPropertyValue('background-image');
            if (bgImage && bgImage !== 'none' && bgImage.includes('{expected_rgb}')) {{
                return bgImage;
            }}

            // 2. Проверяем box-shadow (иногда цвет задан там для свечения)
            let boxShadow = window.getComputedStyle(el).getPropertyValue('box-shadow');
            if (boxShadow && boxShadow !== 'none' && boxShadow.includes('{expected_rgb}')) {{
                return boxShadow;
            }}

            // 3. Проверяем background-color (на случай сплошного цвета)
            let bgColor = window.getComputedStyle(el).getPropertyValue('background-color');
            if (bgColor && bgColor !== 'rgba(0, 0, 0, 0)' && bgColor !== 'transparent') {{
                return bgColor;
            }}

            return 'NO_COLOR_FOUND';
        """
        
        actual_color = browser.driver.execute_script(script)
        
        assert expected_rgb in actual_color, (
            f"❌ Parameter bar color for '{param_name_or_dict}' does not match!\n"
            f"   Expected to contain: {expected_rgb}\n"
            f"   Actual:   {actual_color}"
        )

        return self

    @allure.step("Проверка полосатого градиента (Star Radiation)")
    def verify_param_bar_is_striped(self, param_name: str, stripe_rgb: str):
        """
        Проверяет background-image (градиент) у .param-bar через JS.
        Сначала проверяет видимость элемента через Selene.
        """
        param_key = param_name.lower().replace(" ", "_")
    
        param_bar = browser.element(f"div[data-param-key='{param_key}'] .param-bar")
        param_bar.should(be.visible)
    
        script = (
            f"return window.getComputedStyle("
            f"document.querySelector(\"div[data-param-key='{param_key}'] .param-bar\")"
            f").getPropertyValue('background-image')"
        )
    
        actual_bg_image = browser.driver.execute_script(script)
    
        assert stripe_rgb in actual_bg_image, (
            f"❌ Striped gradient for '{param_name}' does not contain the expected color!\n"
            f"   Expected to contain: {stripe_rgb}\n"
            f"   Actual: {actual_bg_image}"
        )
    
        return self

    @allure.step("Проверка цвета бейджа статуса CIS")
    def verify_cis_status_badge_color(self, color_name: str):
        """
        Универсальная проверка цвета бейджа #cis-status-badge через JS.
        Принимает: 'green', 'yellow', 'red', 'gray'.
        """
        color_map = {
            "green": "rgb(46, 204, 113)",   # #2ecc71
            "yellow": "rgb(241, 196, 15)",  # #f1c40f
            "red": "rgb(231, 76, 60)",      # #e74c3c
            "gray": "rgb(127, 140, 141)"    # #7f8c8d
        }
        
        expected_rgb = color_map.get(color_name.lower())
        assert expected_rgb is not None, (
            f"Invalid color name: '{color_name}'. "
            f"Allowed values: green, yellow, red, gray."
        )

        script = """
            const badge = document.getElementById('cis-status-badge');
            if (!badge) return 'ELEMENT_NOT_FOUND';
            
            const style = window.getComputedStyle(badge);
            return `text: ${style.color} | bg: ${style.backgroundColor} | border: ${style.borderColor}`;
        """
        
        actual_styles = browser.driver.execute_script(script)
        
        assert actual_styles != 'ELEMENT_NOT_FOUND', (
            "Element #cis-status-badge not found on the page!"
        )
        
        assert expected_rgb in actual_styles, (
            f"CIS status badge color mismatch!\n"
            f"   Expected ({color_name}): {expected_rgb}\n"
            f"   Actual styles: {actual_styles}"
        )

        return self 

    @allure.step("Проверка сортировки архива по убыванию CIS Score")
    def verify_archive_sorted_by_score_descending(self):
        """
        Проверяет, что записи в архиве отсортированы по убыванию CIS Score.
        Первая запись должна иметь наивысший процент.
        """

        self.wait_for_data_sync(1)

        web_elements = browser.driver.find_elements(By.CSS_SELECTOR, '.archive-row .cis-value')
        
 
        scores = [
            float(el.text.replace('%', '').strip()) 
            for el in web_elements
        ]
        
        assert len(scores) > 0, (
            "❌ Archive is empty! Cannot verify sorting."
        )
        
        assert scores == sorted(scores, reverse=True), (
            f"❌ Archive is not sorted by CIS Score in descending order!\n"
            f"   Expected: {sorted(scores, reverse=True)}\n"
            f"   Actual:   {scores}"
        )

        return self
    
    #endregion

    # ========================================================================
    # region 4️⃣ 🛠️ ХЕЛПЕРЫ
    # ========================================================================

    def add_and_scan_planets(self, planet_names: list):
        """
        Массовое добавление и сканирование планет.
        Принимает список имен планет для создания.
        """
        for planet_name in planet_names:
            self.click_add_planet()
            self.select_planet(planet_name)
            self.click_analyze_cis()

        return self

    def get_scan_parameter_element(self, param_name: str):
        """
        Возвращает локатор элемента значения параметра.
        Использует надежный атрибут data-param-key и contains() для классов.
        """
        param_key = param_name.lower().replace(" ", "_").strip()
        
        xpath = (
            f"//div[contains(@class, 'param-row') and @data-param-key='{param_key}']"
            f"//div[contains(@class, 'param-value')]"
        )
        
        return browser.element(xpath)
        
    @allure.step("Выбор планеты")
    def select_planet(self, planet_name: str, wait_for_close: bool = True):
        """
        Выбирает планету в модальном окне по тексту лейбла.

        Args:
            planet_name: Название планеты из констант (например, 'MARS', 'EARTH').
            wait_for_close: Если True (по умолчанию) — ждёт закрытия модалки.
                            Если False — не ждёт (для негативных сценариев, например, дубликата).
        """
        target_label = self.planet_labels.element_by(have.text(planet_name))

        with allure.step(f"Ищем карточку планеты с лейблом '{planet_name}'"):
            target_label.should(be.visible)

        with allure.step(f"Кликаем по карточке планеты '{planet_name}'"):
            self._click(target_label.element(".."), f"Planet card '{planet_name}'")

        if wait_for_close:
            with allure.step("Ожидаем закрытие модального окна выбора планеты"):
                self.planet_selector_modal.should(be.hidden)

        return self

    #endregion

