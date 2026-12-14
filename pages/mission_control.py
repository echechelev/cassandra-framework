import allure
from selene import be, browser, have
from selenium.common.exceptions import (
    TimeoutException,
)

from pages.core import CorePage
from tests import data


class MissionControlPage(CorePage):

    # URL
    PATH = data.MISSION_CONTROL_URL

    # Экран приветствия
    plan_mission_btn = browser.element('[data-wm-id="mc-plan-mission-btn"]')

    # Карты
    card_1 = browser.element('[data-wm-id="mc-card-1"]')
    card_2 = browser.element('[data-wm-id="mc-card-2"]')
    card_3 = browser.element('[data-wm-id="mc-card-3"]')
    card_4 = browser.element('[data-wm-id="mc-card-4"]')
    card_5 = browser.element('[data-wm-id="mc-card-5"]')

    # Универсальные элементы
    cancel_btn = browser.element('[data-wm-id="mc-modal-cancel-btn"]')
    accept_btn = browser.element('[data-wm-id="mc-modal-accept-btn"]')
    save_btn = browser.element('[data-wm-id="mc-modal-save-btn"]')
    next_btn = browser.element('[data-wm-id="mc-modal-next-btn"]')
    reset_cancel_btn = browser.element('[data-wm-id="mc-reset-cancel-btn"]')
    reset_confirm_btn = browser.element('[data-wm-id="mc-reset-confirm-btn"]')
    cassandra_launch_btn = browser.element('[data-wm-id="cassandra-btn"]')
    close_modal_error_btn = browser.element('[data-wm-id="mc-error-close-btn"]')
    error_message_modal = browser.element('[data-wm-id="mc-error-message"]')
    error_modal_overlay = browser.element('[data-wm-id="mc-error-modal-overlay"]')
    modal_body = browser.element('[data-wm-id="mc-modal-body"]')

    # Поля и кнопки Карты 1
    arrival_system = browser.element('[data-wm-id="mc-modal-card1-sys-select"]')
    arrival_planet = browser.element('[data-wm-id="mc-modal-card1-planet-select"]')
    card_1_planet_name = browser.element('[data-wm-id="mc-card-1-planet-name"]')

    # Поля и кнопки Карты 2
    type_orbital = browser.element('[data-wm-id="mc-modal-card2-directive-orbital"]')
    type_expedition = browser.element('[data-wm-id="mc-modal-card2-directive-expedition"]')
    type_colonization = browser.element('[data-wm-id="mc-modal-card2-directive-colonization"]')
    card_2_directive_name = browser.element('[data-wm-id="mc-card-2-directive-name"]')
    card_2_lock = browser.element('[data-wm-id="mc-card-2-lock"]')
    card_2_title = browser.element('[data-wm-id="mc-card-2-title"]')


    # Поля и кнопки Карты 3
    type_drive = browser.element('[data-wm-id="mc-modal-card3-engine-select"]')
    card_3_vessel_name = browser.element('[data-wm-id="mc-card-3-vessel-name"]')

    # Поля и кнопки Карты 4
    start_config_btn = browser.element('[data-wm-id="mc-modal-card4-start-config-btn"]')
    sensors_basic = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-basic"]')
    sensors_standard = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-standard"]')
    sensors_deep = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-deep"]')
    shields_minimal = browser.element('[data-wm-id="mc-modal-card4-orb-shields-minimal"]')
    shields_medium = browser.element('[data-wm-id="mc-modal-card4-orb-shields-medium"]')
    shields_full = browser.element('[data-wm-id="mc-modal-card4-orb-shields-full"]')
    control_programmed = browser.element('[data-wm-id="mc-modal-card4-orb-control-programmed"]')
    control_adaptive = browser.element('[data-wm-id="mc-modal-card4-orb-control-adaptive"]')
    control_ai = browser.element('[data-wm-id="mc-modal-card4-orb-control-ai"]')
    card_4_configuration = browser.element('[data-wm-id="mc-card-4-configuration"]')

    # Поля и кнопки Карты 5
    trajectory_zone = browser.element('[data-wm-id="mc-modal-card5-click-zone"]')
    card_5_planet_name = browser.element('[data-wm-id="mc-card-5-planet-name"]')

    

  


    # 0️⃣ 1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣ 8️⃣ 9️⃣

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

    # ========================================================================
    # region 2️⃣ 🖱️ Общие методы для кнопок
    # ========================================================================

    @allure.step("Нажатие кнопки Plan Mission")
    def click_plan_mission_btn(self):
        """
        Кликает по кнопке Plan Mission и ожидает появления Карточки 1 (card-1).
        """
        with allure.step("Кликаем по кнопке Plan Mission"):
            try:
                self.plan_mission_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Plan Mission button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        with allure.step("Ожидаем появления Карточки 1 (card-1)"):
            try:
                self.card_1.should(be.visible)
            except Exception as e:
                raise AssertionError(
                    "❌ Card 1 (card-1) did not appear after click!\n"
                    "   Custom error: element wait timeout"
                ) from e

        return self

    @allure.step("Нажатие кнопки Accept")
    def click_accept_btn(self, check_disappeared: bool = True):
        """
        Даёт время на рендер модалки, кликает по кнопке Accept 
        и (опционально) ждёт её исчезновения.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Accept"):
            try:
                self.accept_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Accept button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Accept"):
                try:
                    self.accept_btn.should(be.hidden)
                except Exception as e:
                    raise AssertionError(
                        "❌ Accept button did not disappear after click!\n"
                        "   Custom error: element wait timeout"
                    ) from e

        return self

    @allure.step("Нажатие кнопки Save")
    def click_save_btn(self, check_disappeared: bool = True):
        """
        Даёт время на рендер модалки, кликает по кнопке Save 
        и (опционально) ждёт её исчезновения.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Save"):
            try:
                self.save_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Save button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Save"):
                try:
                    self.save_btn.should(be.hidden)
                except Exception as e:
                    raise AssertionError(
                        "❌ Save button did not disappear after click!\n"
                        "   Custom error: element wait timeout"
                    ) from e

        return self

    @allure.step("Нажатие кнопки Cancel")
    def click_cancel_btn(self, check_disappeared: bool = True):
        """
        Даёт время на рендер модалки, кликает по кнопке Cancel
        и (опционально) ждёт её исчезновения.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Cancel"):
            try:
                self.cancel_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Cancel button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Cancel"):
                try:
                    self.cancel_btn.should(be.hidden)
                except Exception as e:
                    raise AssertionError(
                        "❌ Cancel button did not disappear after click!\n"
                        "   Custom error: element wait timeout"
                    ) from e

        return self

    @allure.step("Нажатие кнопки Cancel в модалке сброса")
    def click_reset_cancel_btn(self, check_disappeared: bool = True):
        """
        Даёт время на рендер модалки, кликает по кнопке Cancel
        и (опционально) ждёт её исчезновения.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Cancel"):
            try:
                self.reset_cancel_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Cancel button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Cancel"):
                try:
                    self.reset_cancel_btn.should(be.hidden)
                except Exception as e:
                    raise AssertionError(
                        "❌ Cancel button did not disappear after click!\n"
                        "   Custom error: element wait timeout"
                    ) from e

        return self

    @allure.step("Нажатие кнопки Confirm reset в модалке сброса")
    def click_reset_confirm_btn(self, check_disappeared: bool = True):
        """
        Даёт время на рендер модалки, кликает по кнопке Confirm reset
        и (опционально) ждёт её исчезновения.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Confirm reset"):
            try:
                self.reset_confirm_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Confirm reset button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Confirm reset"):
                try:
                    self.reset_confirm_btn.should(be.hidden)
                except Exception as e:
                    raise AssertionError(
                        "❌ Confirm reset button did not disappear after click!\n"
                        "   Custom error: element wait timeout"
                    ) from e

        return self


    @allure.step("Нажатие кнопки Next")
    def click_next_btn(self):
        """
        Даёт время на рендер модалки и кликает по кнопке Next.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Next"):
            try:
                self.next_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Next button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        return self

    @allure.step("Закрытие Error Modal")
    def close_error_modal(self):
        """
        Кликает по кнопке закрытия Error Modal и проверяет её исчезновение.
        """
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке закрытия Error Modal"):
            try:
                self.close_modal_error_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Error Modal close button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        with allure.step("Проверяем, что Error Modal исчезла"):
            try:
                self.error_modal_overlay.should(be.hidden)
            except Exception as e:
                raise AssertionError(
                    "❌ Error Modal did not disappear after close!\n"
                    "   Custom error: element wait timeout"
                ) from e

        return self

    @allure.step("Нажатие на выбранные карточки")
    def click_cards(
        self,
        card_1: bool = False,
        card_2: bool = False,
        card_3: bool = False,
        card_4: bool = False,
        card_5: bool = False,
    ):
        """
        Кликает по выбранным карточкам и проверяет появление ожидаемой кнопки.
        Для карт 1, 2, 3, 5 — проверяет кнопку Cancel.
        Для карты 4 — проверяет кнопку Start Configuration.
        """
        if card_1:
            self._click_and_verify_card(self.card_1, "Card 1")
        if card_2:
            self._click_and_verify_card(self.card_2, "Card 2")
        if card_3:
            self._click_and_verify_card(self.card_3, "Card 3")
        if card_4:
            self._click_and_verify_card(
                self.card_4, "Card 4", expected_button="start_config_btn"
            )
        if card_5:
            self._click_and_verify_card(self.card_5, "Card 5")

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 1
    # ========================================================================

    @allure.step("Заполнение поля Arrival System")
    def fill_arrival_system(self, planet_name: str):
        """
        Открывает селект-поле Arrival System и выбирает планету по тексту.
        """
        with allure.step("Кликаем по полю Arrival System"):
            try:
                self.arrival_system.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Arrival System field!\n"
                    "   Custom error: field not found or not clickable"
                ) from e

        with allure.step(f"Выбираем планету '{planet_name}' из списка"):
            try:
                browser.element(f"//option[text()='{planet_name}']").click()
                self.modal_body.click()
            except Exception as e:
                raise AssertionError(
                    f"❌ Failed to select planet '{planet_name}'!\n"
                    "   Custom error: planet not found in the dropdown list"
                ) from e

        return self

    @allure.step("Заполнение поля Arrival Planet")
    def fill_arrival_planet(self, planet_name: str):
        """
        Открывает селект-поле Arrival Planet и выбирает планету по тексту.
        """
        with allure.step("Кликаем по полю Arrival Planet"):
            try:
                self.arrival_planet.click()
                self.modal_body.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Arrival Planet field!\n"
                    "   Custom error: field not found or not clickable"
                ) from e

        with allure.step(f"Выбираем планету '{planet_name}' из списка"):
            try:
                browser.element(f"//option[text()='{planet_name}']").click()
            except Exception as e:
                raise AssertionError(
                    f"❌ Failed to select planet '{planet_name}'!\n"
                    "   Custom error: planet not found in the dropdown list"
                ) from e

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 2
    # ========================================================================

    @allure.step("Выбор директивы миссии")
    def select_directive(
        self,
        orbital: bool = False,
        expedition: bool = False,
        colonization: bool = False,
    ):
        """
        Кликает по выбранной директиве и проверяет её выделение.
        """
        if orbital:
            self._click_and_verify_directive(self.type_orbital, "ORBITAL")
        if expedition:
            self._click_and_verify_directive(self.type_expedition, "EXPEDITION")
        if colonization:
            self._click_and_verify_directive(self.type_colonization, "COLONIZATION")

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 3
    # ========================================================================

    @allure.step("Заполнение поля Drive Type")
    def fill_drive_type(self, drive_name: str):
        """
        Открывает селект-поле Drive Type и выбирает двигатель по тексту.
        """
        with allure.step("Кликаем по полю Drive Type"):
            try:
                self.type_drive.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Drive Type field!\n"
                    "   Custom error: field not found or not clickable"
                ) from e

        with allure.step(f"Выбираем двигатель '{drive_name}' из списка"):
            try:
                browser.element(f"//option[text()='{drive_name}']").click()
                self.modal_body.click()
            except Exception as e:
                raise AssertionError(
                    f"❌ Failed to select drive '{drive_name}'!\n"
                    "   Custom error: drive not found in the dropdown list"
                ) from e

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 4
    # ========================================================================

    @allure.step("Нажатие кнопки Start Configuration")
    def click_start_config_btn(self):
        """
        Кликает по кнопке Start Configuration и ожидает появления кнопки Next.
        """
        with allure.step("Кликаем по кнопке Start Configuration"):
            try:
                self.start_config_btn.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Start Configuration button!\n"
                    "   Custom error: button not found or not clickable"
                ) from e

        with allure.step("Ожидаем появления кнопки Next (next-btn)"):
            try:
                self.next_btn.should(be.visible)
            except Exception as e:
                raise AssertionError(
                    "❌ Next button (next-btn) did not appear after click!\n"
                    "   Custom error: element wait timeout"
                ) from e

        return self

    @allure.step("Выбор орба конфигурации: {orb_name}")
    def select_config_orb(self, orb_name: str) -> "MissionControlPage":
        """
        Выбирает орб конфигурации на Карте 4.
    
        Args:
            orb_name: Короткое имя орба с подчёркиваниями.
                    Допустимые значения:
                        Шаг 1 (Sensors): sensors_basic, sensors_standard, sensors_deep
                        Шаг 2 (Shields): shields_minimal, shields_medium, shields_full
                        Шаг 3 (Control): control_programmed, control_adaptive, control_ai
        """
        
        data_wm_id = f"mc-modal-card4-orb-{orb_name.replace('_', '-')}"
    
        with allure.step(f"Кликаем по орбу с data-wm-id='{data_wm_id}'"):
            try:
                orb_element = browser.element(f"[data-wm-id='{data_wm_id}']")
                orb_element.should(be.visible)
                orb_element.click()
            except Exception as e:
                raise AssertionError(
                    f"❌ Failed to select config orb '{orb_name}'!\n"
                    f"   data-wm-id: {data_wm_id}\n"
                    f"   Custom error: orb not found or not clickable"
                ) from e

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 5
    # ========================================================================

    @allure.step("Клик по зоне расчёта траектории (Trajectory Zone)")
    def click_trajectory_zone(self):
        """
        Кликает по зоне расчёта траектории на Карте 5 и ждёт завершения анимации.
        Анимация занимает ~5 сек + запас на рендер = 6 сек.
        """
        with allure.step("Кликаем по зоне расчёта траектории"):
            try:
                self.trajectory_zone.click()
            except Exception as e:
                raise AssertionError(
                    "❌ Failed to click the Trajectory Zone!\n"
                    "   Custom error: zone not found or not clickable"
                ) from e

        with allure.step("Ожидаем завершения расчёта траектории (6 сек)"):
            self.wait_for_data_sync(6)

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================


    # endregion

    # ========================================================================
    # region 4️⃣ 🛠️ ХЕЛПЕРЫ
    # ========================================================================
    

    def fill_card_1(self, system_name: str, planet_name: str):
        """
        Полностью заполняет Карточку 1 (позитивный сценарий).
        Включает нажатие Plan Mission, выбор карточки, заполнение полей и Accept.
        """
        self.click_plan_mission_btn()
        self.click_cards(card_1=True)
        self.fill_arrival_system(system_name)
        self.fill_arrival_planet(planet_name)
        self.click_accept_btn()
        return self

    def fill_card_2(self, directive: str):
        """
        Полностью заполняет Карточку 2 (позитивный сценарий):
        """
        self.click_cards(card_2=True)

        directive = directive.lower()
        if directive == "orbital":
            self.select_directive(orbital=True)
        elif directive == "expedition":
            self.select_directive(expedition=True)
        elif directive == "colonization":
            self.select_directive(colonization=True)
        else:
            raise ValueError(
                f"❌ Unknown directive: '{directive}'!\n"
                "   Custom error: choose from 'orbital', 'expedition', 'colonization'."
            )

        self.click_accept_btn()
        return self

    def fill_card_3(self, drive_name: str):
        """
        Полностью заполняет Карточку 3 (позитивный сценарий).
        Включает нажатие на карточку, выбор двигателя и Accept.
        """
        self.click_cards(card_3=True)
        self.fill_drive_type(drive_name)
        self.click_accept_btn()
        return self


    def fill_card_4(
        self,
        sensors: str,
        shields: str,
        control: str,
    ) -> "MissionControlPage":
        """
        Полностью заполняет Карту 4 (позитивный сценарий).
        Включает нажатие на карточку, Start Configuration, выбор трёх орбов и Accept.

        Args:
            sensors: sensors_basic | sensors_standard | sensors_deep
            shields: shields_minimal | shields_medium | shields_full
            control: control_programmed | control_adaptive | control_ai
        """
        self.click_cards(card_4=True)
        self.click_start_config_btn()

        self.select_config_orb(sensors)
        self.click_next_btn()

        self.select_config_orb(shields)
        self.click_next_btn()

        self.select_config_orb(control)
        self.click_accept_btn()

        return self

    def fill_card_5(self) -> "MissionControlPage":
        """
        Полностью заполняет Карту 5 (позитивный сценарий).
        Включает нажатие на карточку, расчёт траектории и Accept.
        """
        self.click_cards(card_5=True)
        self.click_trajectory_zone()
        self.click_accept_btn()
        return self

    # endregion

    # ========================================================================
    # region 7️⃣ 🔒 ПРИВАТНЫЕ МЕТОДЫ
    # ========================================================================

    def _click_and_verify_card(
        self,
        card_element,
        card_name: str,
        expected_button: str = "cancel",
    ):
        """
        Приватный метод: клик по карточке и проверка появления ожидаемой кнопки.
    
        Args:
            card_element: Элемент карточки для клика.
            card_name: Имя карточки для логов ("Card 1", "Card 2" и т.д.).
            expected_button: Какую кнопку проверять после клика.
                            "cancel" — для карт 1, 2, 3, 5.
                            "start_config_btn" — для карты 4.
        """
        with allure.step(f"Клик по {card_name}"):
            card_element.click()

        if expected_button == "start_config_btn":
            button_element = self.start_config_btn
            button_name = "Start Configuration"
        else:
            button_element = self.cancel_btn
            button_name = "Cancel"

        with allure.step(f"Проверяем появление кнопки '{button_name}'"):
            try:
                button_element.should(be.visible)
            except Exception as e:
                raise AssertionError(
                    f"❌ {button_name} button not found on {card_name}!\n"
                    "   Custom error: element wait timeout"
                ) from e

    def _click_and_verify_directive(self, directive_element, directive_name: str):
            """
            Приватный метод: кликает по директиве и проверяет её выделение.
            """
            with allure.step(f"Кликаем по директиве '{directive_name}'"):
                try:
                    directive_element.click()
                except Exception as e:
                    raise AssertionError(
                        f"❌ Failed to click the '{directive_name}' directive!\n"
                        "   Custom error: directive not found or not clickable"
                    ) from e
    
            with allure.step(f"Проверяем выделение директивы '{directive_name}'"):
                try:
                    # Проверяем, что у круга внутри директивы появился класс directive-selected
                    directive_element.element(".route-circle-card-1").should(
                        have.css_class("directive-selected")
                    )
                except Exception as e:
                    raise AssertionError(
                        f"❌ Directive '{directive_name}' was not selected!\n"
                        "   Custom error: class 'directive-selected' not found"
                    ) from e
    

    # endregion
