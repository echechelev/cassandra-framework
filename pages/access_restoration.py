import allure
from selene import be, browser, have

from pages.core import CorePage
from tests import data


class AccessRestorationPage(CorePage):

    # URL
    PATH = data.ACCESS_RESTORATION_URL
    
    # Поля ввода
    callsign_input = browser.element('[data-wm-id="restoration-callsign-input"]')
    recovery_cipher_input = browser.element('[data-wm-id="restoration-recovery-cipher-input"]')
    new_access_code_input = browser.element('[data-wm-id="restoration-new-access-code-input"]')
    confirm_access_code_input = browser.element('[data-wm-id="restoration-confirm-access-code-input"]')

    # Кнопки
    toggle_new_access_code_btn = browser.element('[data-wm-id="restoration-toggle-new-access-code"]')
    toggle_confirm_access_code_btn = browser.element('[data-wm-id="restoration-toggle-confirm-access-code"]')
    restore_access_btn = browser.element('[data-wm-id="restoration-restore-btn"]')
    
    # Информационные панели
    page_subtitle = browser.element('[data-wm-id="restoration-page-subtitle"]')
    error_message = browser.element('[data-wm-id="restoration-error-message"]')
    success_message = browser.element('[data-wm-id="restoration-success-message"]')
    summary_block = browser.element('[data-wm-id="restoration-summary"]')
    sum_callsign = browser.element('[data-wm-id="sum-callsign"]')
    sum_role = browser.element('[data-wm-id="sum-role"]')
    sum_function = browser.element('[data-wm-id="sum-function"]')
    sum_id = browser.element('[data-wm-id="sum-id"]')
    sum_new_code = browser.element('[data-wm-id="sum-new-code"]')

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("Открытие страницы восстановления")
    def open(self):
        """Открывает страницу восстановления и проверяет её загрузку.

        Returns:
            self: Экземпляр AccessRestorationPage для chaining-а методов.
        """
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.ACCESS_RESTORATION_URL)    
            self.callsign_input.should(be.visible)

        return self

    # ========================================================================
    # region 2️⃣ ⌨️ ЗАПОЛНЕНИЕ ПОЛЕЙ
    # ========================================================================

    @allure.step("Ввод позывного")
    def enter_callsign(self, callsign: str, clear: bool = False):
        """Вводит позывной. По умолчанию просто дописывает, если clear=True — очищает поле."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'Callsign': '{callsign}'"):
                self.callsign_input.set_value(callsign)
        else:
            with allure.step(f"Дозапись в поле 'Callsign': '{callsign}'"):
                self.callsign_input.type(callsign)
        return self

    @allure.step("Ввод шифра восстановления")
    def enter_recovery_cipher(self, cipher: str, clear: bool = False):
        """Вводит шифр восстановления доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'Recovery Cipher': '{cipher}'"):
                self.recovery_cipher_input.set_value(cipher)
        else:
            with allure.step(f"Дозапись в поле 'Recovery Cipher': '{cipher}'"):
                self.recovery_cipher_input.type(cipher)
        return self

    @allure.step("Ввод нового кода доступа")
    def enter_new_access_code(self, new_code: str, clear: bool = False):
        """Вводит новый код доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'New access code': '{new_code}'"):
                self.new_access_code_input.set_value(new_code)
        else:
            with allure.step(f"Дозапись в поле 'New access code': '{new_code}'"):
                self.new_access_code_input.type(new_code)
        return self

    @allure.step("Подтверждение нового кода доступа")
    def enter_confirm_access_code(self, code: str, clear: bool = False):
        """Подтверждает новый код доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'Confirm access code': '{code}'"):
                self.confirm_access_code_input.set_value(code)
        else:
            with allure.step(f"Дозапись в поле 'Confirm access code': '{code}'"):
                self.confirm_access_code_input.type(code)
        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🖱️ Методы для кнопок 
    # ========================================================================

    @allure.step("Нажатие на кнопку восстановления доступа")
    def click_restore_access(self, wait_for_success: bool = True):
        """
        1. Кликает на кнопку RESTORE ACCESS
        2. Ждёт смены статуса телеметрии (уход из SYSTEM READY)
        3. (Опционально) Ждёт появления блока сводки (summary_block) на экране успеха
        
        Args:
            wait_for_success: Если True (по умолчанию), ждёт появления экрана успеха.
                            Если False, просто кликает (для негативных тестов).
        """
        with allure.step("Кликаем по кнопке Restore Access"):
            self._click(self.restore_access_btn, "Restore Access")

        with allure.step("Ожидание смены статуса телеметрии"):
            self.system_telemetry.should(have.no.text("SYSTEM READY"))

        if wait_for_success:
            with allure.step("Ждём появления блока сводки (экран успеха)"):
                self.summary_block.should(be.visible)

        return self

    @allure.step("Нажатие на кнопку Toggle New Access Code")
    def click_toggle_new_access_code(self):
        """Переключает видимость поля нового кода доступа."""
        with allure.step("Кликаем по кнопке Toggle New Access Code"):
            self._click(self.toggle_new_access_code_btn, "Toggle New Access Code")
        return self

    @allure.step("Нажатие на кнопку Toggle Confirm Access Code")
    def click_toggle_confirm_access_code(self):
        """Переключает видимость поля подтверждения кода доступа."""
        with allure.step("Кликаем по кнопке Toggle Confirm Access Code"):
            self._click(self.toggle_confirm_access_code_btn, "Toggle Confirm Access Code")
        return self

    # endregion