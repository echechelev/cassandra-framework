import allure
from selene import be, browser, have
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.core import CorePage
from tests import data


class SignupPage(CorePage):

    # URL
    PATH = data.SIGNUP_URL

    # Поля ввода
    full_name_input = browser.element('[data-wm-id="signup-full-name-input"]')
    callsign_input = browser.element('[data-wm-id="signup-callsign-input"]')
    role_select = browser.element('[data-wm-id="signup-role-select"]')
    function_input = browser.element('[data-wm-id="signup-function-input"]')
    access_code_input = browser.element('[data-wm-id="signup-access-code-input"]')
    confirm_access_code_input = browser.element('[data-wm-id="signup-confirm-code-input"]')
    recovery_cipher_input = browser.element('[data-wm-id="signup-recovery-cipher-input"]')

    # Кнопки
    proceed_btn = browser.element('[data-wm-id="signup-proceed-btn"]')
    back_to_operator_data_btn = browser.element('[data-wm-id="signup-back-btn"]')
    complete_btn = browser.element('[data-wm-id="signup-complete-btn"]')
    toggle_access_code_btn = browser.element('[data-wm-id="signup-toggle-access-code"]')
    toggle_confirm_code_btn = browser.element('[data-wm-id="signup-toggle-confirm-code"]')

    # Информационные панели
    error_message = browser.element('[data-wm-id="signup-error-message"]')
    error_security_message = browser.element('[data-wm-id="signup-security-error"]')
    page_subtitle = browser.element('[data-wm-id="signup-page-subtitle"]')
    activation_logo = browser.element('[data-wm-id="signup-activation-logo"]')
    sum_callsign = browser.element('[data-wm-id="sum-callsign"]')
    sum_name = browser.element('[data-wm-id="sum-name"]')
    sum_role = browser.element('[data-wm-id="sum-role"]')
    sum_function = browser.element('[data-wm-id="sum-function"]')
    sum_level = browser.element('[data-wm-id="sum-level"]')
    sum_id = browser.element('[data-wm-id="sum-id"]')

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================
    @allure.step("Открытие страницы регистрации")
    def open(self):
        """Открывает страницу регистрации и проверяет её загрузку."""
        browser.open(self.PATH)
        self.wait_for_url(data.SIGNUP_URL)
        self.full_name_input.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ ⌨️ ЗАПОЛНЕНИЕ ПОЛЕЙ
    # ========================================================================
    @allure.step("Ввод имени оператора")
    def enter_full_name(self, name: str, clear: bool = False):
        """Вводит имя оператора. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            self.full_name_input.set_value(name)
        else:
            self.full_name_input.type(name)

        return self

    @allure.step("Ввод шифра восстановления")
    def enter_recovery_cipher(self, cipher: str, clear: bool = False):
        """Вводит шифр восстановления доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            self.recovery_cipher_input.set_value(cipher)
        else:
            self.recovery_cipher_input.type(cipher)

        return self

    @allure.step("Ввод кода доступа")
    def enter_access_code(self, code: str, clear: bool = False):
        """Вводит код доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            self.access_code_input.set_value(code)
        else:
            self.access_code_input.type(code)

        return self

    @allure.step("Подтверждение кода доступа")
    def enter_confirm_access_code(self, code: str, clear: bool = False):
        """Подтверждает код доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            self.confirm_access_code_input.set_value(code)
        else:
            self.confirm_access_code_input.type(code)

        return self

    @allure.step("Выбор роли из выпадающего списка")
    def select_role(self, role_value: str):
        """Выбирает роль из выпадающего списка по атрибуту value.

        Args:
            role_value: Значение атрибута value (например, 'ENGINEER').
        """
        webelement = browser.driver.find_element(
            By.CSS_SELECTOR, '[data-wm-id="signup-role-select"]'
        )
        Select(webelement).select_by_value(role_value)

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🖱️ Методы для кнопок 
    # ========================================================================
    @allure.step("Нажатие на кнопку Complete Registration и ожидание ответа системы")
    def click_complete_registration(self):
        """Кликает по кнопке COMPLETE REGISTRATION и ожидает смены статуса телеметрии."""

        self._click(self.complete_btn, "Complete Registration")
        self.system_telemetry.should(have.no.text("SYSTEM READY"))

        return self    

    @allure.step("Нажатие на кнопку Proceed")
    def click_proceed(self):
        """Кликает по кнопке Proceed для перехода к следующему шагу."""

        self._click(self.proceed_btn, "Proceed")
        return self

    @allure.step("Нажатие на кнопку Back to operator data")
    def click_back_operator_data(self):
        """Кликает по кнопке Back to operator data для возврата на Шаг 1."""
        self._click(self.back_to_operator_data_btn, "Back to operator data")
        return self

    @allure.step("Переключение видимости Access Code")
    def click_toggle_access_code(self):
        """Переключает видимость поля кода доступа."""
        self._click(self.toggle_access_code_btn, "Toggle Access Code")
        return self

    @allure.step("Переключение видимости Confirm Code")
    def click_toggle_confirm_code(self):
        """Переключает видимость поля подтверждения кода."""
        self._click(self.toggle_confirm_code_btn, "Toggle Confirm Code")
        return self   

    # endregion

    # ========================================================================
    # region 4️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка типа поля после переключения видимости")
    def verify_field_type_after_toggle(
        self,
        access_code: bool = False,
        confirm_code: bool = False,
        expected_type: str = "text",
    ):
        """Проверяет атрибут type у полей после переключения видимости.

        Args:
            access_code: Если True, проверяет тип поля Access Code.
            confirm_code: Если True, проверяет тип поля Confirm Access Code.
            expected_type: Ожидаемый тип ('password' или 'text'). По умолчанию 'text'.
        """
        if access_code:
            self.access_code_input.should(have.attribute("type", expected_type))
        if confirm_code:
            self.confirm_access_code_input.should(have.attribute("type", expected_type))

        return self

    @allure.step("Проверка значения поля")
    def verify_field_value(self, element, expected_value: str):
        """Проверяет, что поле ввода содержит ожидаемое значение."""
        element.should(have.value(expected_value))
        
        return self

    # endregion
    # ========================================================================
