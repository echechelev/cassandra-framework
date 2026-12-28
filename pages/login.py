import allure
from selene import be, browser, have

from pages.core import CorePage
from tests import data


class LoginPage(CorePage):

    # ========================================================================
    # region 📍 ЛОКАТОРЫ
    # ========================================================================

    # URL
    PATH = data.LOGIN_URL

    # Поля ввода
    callsign_input = browser.element('[data-wm-id="login-callsign-input"]')
    access_code_input = browser.element('[data-wm-id="login-access-code-input"]')

    # Кнопки
    establish_connect_btn = browser.element('[data-wm-id="establish-connect-btn"]')
    toggle_password_btn = browser.element('[data-wm-id="toggle-password-btn"]')

    # Информационные панели
    page_subtitle = browser.element('[data-wm-id="login-page-subtitle"]')
    auth_error_message = browser.element('[data-wm-id="auth-error-message"]')

    # endregion

    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================
    @allure.step("Открытие страницы авторизации")
    def open(self):
        """Открывает страницу авторизации и проверяет её загрузку."""
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(expected_url_part=data.LOGIN_URL)
            self.callsign_input.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ ⌨️ ЗАПОЛНЕНИЕ ПОЛЕЙ
    # ========================================================================
    @allure.step("Ввод позывного")
    def enter_callsign(self, callsign: str, clear: bool = False):
        """Вводит позывной. По умолчанию дописывает, если clear=True — очищает поле."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'Callsign': '{callsign}'"):
                self.callsign_input.set_value(callsign)
        else:
            with allure.step(f"Дозапись в поле 'Callsign': '{callsign}'"):
                self.callsign_input.type(callsign)

        return self

    @allure.step("Ввод кода доступа")
    def enter_access_code(self, new_code: str, clear: bool = False):
        """Вводит код доступа. По умолчанию дописывает, если clear=True — очищает."""
        if clear:
            with allure.step(f"Очистка и ввод в поле 'Access code': '{new_code}'"):
                self.access_code_input.set_value(new_code)
        else:
            with allure.step(f"Дозапись в поле 'Access code': '{new_code}'"):
                self.access_code_input.type(new_code)

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🖱️ Методы для кнопок 
    # ========================================================================
    @allure.step("Нажатие на кнопку Establish Connect и ожидание ответа системы")
    def click_establish_connect(self):
        """Кликает по кнопке и ждёт, пока JS обработает запрос."""
        self._click(self.establish_connect_btn, "Establish Connect")

        with allure.step("Ожидание смены статуса телеметрии (уход из SYSTEM READY)"):
            self.system_telemetry.should(have.no.text("SYSTEM READY"))

        return self

    @allure.step("Нажатие на кнопку Toggle password")
    def click_toggle_password(self):
        """Переключает видимость пароля."""
        with allure.step("Кликаем по кнопке Toggle password"):
            self._click(self.toggle_password_btn, "Toggle password")

        return self

    # endregion
