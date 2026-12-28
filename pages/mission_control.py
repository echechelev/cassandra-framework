import json
import math
import time

import allure
from selene import be, browser, have

from pages.core import CorePage
from tests import data


class MissionControlPage(CorePage):

    # ========================================================================
    # region 🧩 ОБЩИЕ ЭЛЕМЕНТЫ (ЛОКАТОРЫ)
    # ========================================================================

    # URL
    PATH = data.MISSION_CONTROL_URL

    # -- Экран приветствия (до нажатия "Plan Mission") --
    plan_mission_btn = browser.element('[data-wm-id="mc-plan-mission-btn"]')
    welcome_text = browser.element('[data-wm-id="mc-welcome-text"]')
    wizard_cards = browser.element('[data-wm-id="mc-wizard-cards-container"]')

    # -- Кнопки действий --
    cancel_btn = browser.element('[data-wm-id="mc-modal-cancel-btn"]')
    accept_btn = browser.element('[data-wm-id="mc-modal-accept-btn"]')
    save_btn = browser.element('[data-wm-id="mc-modal-save-btn"]')
    next_btn = browser.element('[data-wm-id="mc-modal-next-btn"]')
    back_btn = browser.element('[data-wm-id="mc-modal-back-btn"]')

    # -- Кнопки сброса --
    reset_cancel_btn = browser.element('[data-wm-id="mc-reset-cancel-btn"]')
    reset_confirm_btn = browser.element('[data-wm-id="mc-reset-confirm-btn"]')

    # -- Кнопка CASSANDRA --
    cassandra_launch_btn = browser.element('[data-wm-id="cassandra-btn"]')

    # -- Элементы модалки ошибок --
    close_modal_error_btn = browser.element('[data-wm-id="mc-error-close-btn"]')
    error_message_modal = browser.element('[data-wm-id="mc-error-message"]')
    error_modal_overlay = browser.element('[data-wm-id="mc-error-modal-overlay"]')

    # -- Общие контейнеры модалок --
    modal_body = browser.element('[data-wm-id="mc-modal-body"]')
    card_modal_container = browser.element('[data-wm-id="mc-modal-container"]')
    reset_modal_container = browser.element('[data-wm-id="mc-reset-content"]')

    # endregion

    # ========================================================================
    # region 🎯 КАРТА 1: MISSION DESTINATION (ЛОКАТОРЫ)
    # ========================================================================

    # -- Элементы самой карточки (видны в визарде) --
    card_1 = browser.element('[data-wm-id="mc-card-1"]')
    card_1_lock = browser.element('[data-wm-id="mc-card-1-lock"]')
    card_1_title = browser.element('[data-wm-id="mc-card-1-title"]')
    card_1_status = browser.element('[data-wm-id="mc-card-1-status"]')
    card_1_planet_name = browser.element('[data-wm-id="mc-card-1-planet-name"]')

    # -- Элементы модалки Карты 1 (видны только при открытии) --
    modal_card_1_title = browser.element('[data-wm-id="mc-modal-card-1-title"]')
    modal_card_1_warning_text = browser.element('[data-wm-id="mc-modal-card1-warning-text"]')
    modal_card_1_circle_target_label = browser.element('[data-wm-id="mc-route-target-label"]')
    modal_card_1_system_select = browser.element('[data-wm-id="mc-modal-card1-sys-select"]')
    modal_card_1_planet_select = browser.element('[data-wm-id="mc-modal-card1-planet-select"]')
    modal_card_1_cis_value = browser.element('[data-wm-id="mc-modal-card1-cis-value"]')
    modal_card_1_distance_value = browser.element('[data-wm-id="mc-modal-card1-distance-value"]')
    modal_card_1_flight_time_value = browser.element('[data-wm-id="mc-modal-card1-flight-time-value"]')

    # endregion

    # ========================================================================
    # region 📋 КАРТА 2: MISSION DIRECTIVE (ЛОКАТОРЫ)
    # ========================================================================

    # -- Элементы самой карточки (видны в визарде) --
    card_2 = browser.element('[data-wm-id="mc-card-2"]')
    card_2_lock = browser.element('[data-wm-id="mc-card-2-lock"]')
    card_2_title = browser.element('[data-wm-id="mc-card-2-title"]')
    card_2_status = browser.element('[data-wm-id="mc-card-2-status"]')
    card_2_directive_name = browser.element('[data-wm-id="mc-card-2-directive-name"]')
    card_2_tap_hint = browser.element('[data-wm-id="mc-card-2-hint"]')

    # -- Элементы модалки Карты 2 (видны только при открытии) --
    modal_card_2_title = browser.element('[data-wm-id="mc-modal-card-2-title"]')
    modal_card_2_info_text = browser.element('[data-wm-id="mc-modal-card2-info-text"]')
    modal_card_2_type_orbital = browser.element('[data-wm-id="mc-modal-card2-directive-orbital"]')
    modal_card_2_type_expedition = browser.element('[data-wm-id="mc-modal-card2-directive-expedition"]')
    modal_card_2_type_colonization = browser.element('[data-wm-id="mc-modal-card2-directive-colonization"]')
    modal_card_2_directive_expedition_circle = browser.element('[data-wm-id="mc-modal-card2-directive-expedition"] .route-circle-card-1')

    # endregion

    # ========================================================================
    # region 🚀 КАРТА 3: VESSEL & ENGINE (ЛОКАТОРЫ)
    # ========================================================================

    # -- Элементы самой карточки (видны в визарде) --
    card_3 = browser.element('[data-wm-id="mc-card-3"]')
    card_3_lock = browser.element('[data-wm-id="mc-card-3-lock"]')
    card_3_title = browser.element('[data-wm-id="mc-card-3-title"]')
    card_3_status = browser.element('[data-wm-id="mc-card-3-status"]')
    card_3_engine_name = browser.element('[data-wm-id="mc-card-3-subtitle"]')
    card_3_vessel_name = browser.element('[data-wm-id="mc-card-3-vessel-name"]')
    card_3_tap_hint = browser.element('[data-wm-id="mc-card-3-hint"]')

    # -- Элементы модалки Карты 3 (видны только при открытии) --
    modal_card_3_title = browser.element('[data-wm-id="mc-modal-card-3-title"]')
    modal_card_3_vessel_type = browser.element('[data-wm-id="mc-modal-card3-vessel-type"]')
    modal_card_3_vessel_name = browser.element('[data-wm-id="mc-modal-card3-vessel-name"]')
    modal_card_3_engine_select = browser.element('[data-wm-id="mc-modal-card3-engine-select"]')
    modal_card_3_engine_info_text = browser.element('[data-wm-id="mc-modal-card3-engine-info-text"]')
    modal_card_3_engine_info_container = browser.element('[data-wm-id="mc-modal-card3-engine-info-container"]')

    # endregion

    # ========================================================================
    # region ⚙️ КАРТА 4: CONFIGURATION (MODIFIERS) (ЛОКАТОРЫ)
    # ========================================================================

    # -- Элементы самой карточки (видны в визарде) --
    card_4 = browser.element('[data-wm-id="mc-card-4"]')
    card_4_lock = browser.element('[data-wm-id="mc-card-4-lock"]')
    card_4_title = browser.element('[data-wm-id="mc-card-4-title"]')
    card_4_status = browser.element('[data-wm-id="mc-card-4-status"]')
    card_4_configuration = browser.element('[data-wm-id="mc-card-4-configuration"]')
    card_4_tap_hint = browser.element('[data-wm-id="mc-card-4-hint"]')

    # -- Элементы модалки Карты 4 (видны только при открытии) --
    modal_card_4_title = browser.element('[data-wm-id="mc-modal-card-4-title"]')
    modal_card_4_start_config_btn = browser.element('[data-wm-id="mc-modal-card4-start-config-btn"]')
    modal_card_4_total_container = browser.element('[data-wm-id="mc-modal-card4-totals-container"]')
    modal_card_4_total_speed = browser.element('[data-wm-id="mc-modal-card4-total-speed"]')
    modal_card_4_total_success = browser.element('[data-wm-id="mc-modal-card4-total-success"]')
    modal_card_4_sensors_basic = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-basic"]')
    modal_card_4_sensors_standard = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-standard"]')
    modal_card_4_sensors_deep = browser.element('[data-wm-id="mc-modal-card4-orb-sensors-deep"]')
    modal_card_4_shields_minimal = browser.element('[data-wm-id="mc-modal-card4-orb-shields-minimal"]')
    modal_card_4_shields_medium = browser.element('[data-wm-id="mc-modal-card4-orb-shields-medium"]')
    modal_card_4_shields_full = browser.element('[data-wm-id="mc-modal-card4-orb-shields-full"]')
    modal_card_4_control_programmed = browser.element('[data-wm-id="mc-modal-card4-orb-control-programmed"]')
    modal_card_4_control_adaptive = browser.element('[data-wm-id="mc-modal-card4-orb-control-adaptive"]')
    modal_card_4_control_ai = browser.element('[data-wm-id="mc-modal-card4-orb-control-ai"]')

    # endregion

    # ========================================================================
    # region 🌀 КАРТА 5: TRAJECTORY (ЛОКАТОРЫ)
    # ========================================================================

    # -- Элементы самой карточки (видны в визарде) --
    card_5 = browser.element('[data-wm-id="mc-card-5"]')
    card_5_lock = browser.element('[data-wm-id="mc-card-5-lock"]')
    card_5_title = browser.element('[data-wm-id="mc-card-5-title"]')
    card_5_status = browser.element('[data-wm-id="mc-card-5-status"]')
    card_5_planet_name = browser.element('[data-wm-id="mc-card-5-planet-name"]')
    card_5_tap_hint = browser.element('[data-wm-id="mc-card-5-hint"]')

    # -- Элементы модалки Карты 5 (видны только при открытии) --
    modal_card_5_title = browser.element('[data-wm-id="mc-modal-card-5-title"]')
    modal_card_5_trajectory_zone = browser.element('[data-wm-id="mc-modal-card5-click-zone"]')
    modal_card_5_click_hint = browser.element('[data-wm-id="mc-modal-card5-click-hint"]')
    modal_card_5_data_block = browser.element('[data-wm-id="mc-modal-card5-data-block"]')
    modal_card_5_speed_value = browser.element('[data-wm-id="mc-modal-card5-speed-value"]')
    modal_card_5_time_value = browser.element('[data-wm-id="mc-modal-card5-time-value"]')
    modal_card_5_success_value = browser.element('[data-wm-id="mc-modal-card5-success-value"]')

    # endregion

    # ========================================================================
    # region 🚀 ФИНАЛЬНЫЙ ЭКРАН ЗАПУСКА (ЛОКАТОРЫ)
    # ========================================================================

    launch_container = browser.element('[data-wm-id="mc-post-launch-data-block"]')
    launch_screen_title = browser.element('[data-wm-id="mc-post-launch-title"]')
    launch_screen_destination = browser.element('[data-wm-id="mc-post-launch-destination-value"]')
    launch_screen_speed = browser.element('[data-wm-id="mc-post-launch-speed-value"]')
    launch_screen_flight_time = browser.element('[data-wm-id="mc-post-launch-flight-time-value"]')
    launch_screen_launch_time = browser.element('[data-wm-id="mc-post-launch-launch-time-value"]')
    launch_screen_eta = browser.element('[data-wm-id="mc-post-launch-eta-value"]')
    launch_screen_success = browser.element('[data-wm-id="mc-post-launch-success-value"]')
    launch_screen_new_mission_btn = browser.element('[data-wm-id="mc-post-launch-new-mission-btn"]')

    # endregion
   
    # ========================================================================
    # region 1️⃣ 🌐 НАВИГАЦИЯ
    # ========================================================================

    @allure.step("Открытие страницы контроля миссий")
    def open(self):
        """Открывает страницу контроля миссий и проверяет её загрузку."""
        with allure.step(f"Открываем страницу: {self.PATH}"):
            browser.open(self.PATH)

        with allure.step("Проверяем URL и отрисовку элементов"):
            self.wait_for_url(data.MISSION_CONTROL_URL)
            self.plan_mission_btn.should(be.visible)

        return self

    # endregion

    # ========================================================================
    # region 2️⃣ 🖱️ Общие методы для кнопок
    # ========================================================================
    @allure.step("Нажатие кнопки Plan Mission")
    def click_plan_mission_btn(self):
        """Кликает по кнопке Plan Mission и ожидает появления Карточки 1."""
        with allure.step("Кликаем по кнопке Plan Mission"):
            self._click(self.plan_mission_btn, "Plan Mission")

        with allure.step("Ожидаем появления Карточки 1 (card-1)"):
            self.card_1.should(be.visible)

        return self

    @allure.step("Нажатие кнопки Accept")
    def click_accept_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Accept и (опционально) ждёт её исчезновения."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Accept"):
            self._click(self.accept_btn, "Accept")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Accept"):
                self.accept_btn.should(be.hidden)

        return self

    @allure.step("Нажатие кнопки Save")
    def click_save_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Save и (опционально) ждёт её исчезновения."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Save"):
            self._click(self.save_btn, "Save")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Save"):
                self.save_btn.should(be.hidden)

        return self

    @allure.step("Нажатие кнопки Cancel")
    def click_cancel_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Cancel и (опционально) ждёт её исчезновения."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Cancel"):
            self._click(self.cancel_btn, "Cancel")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Cancel"):
                self.cancel_btn.should(be.hidden)

        return self

    @allure.step("Нажатие кнопки Cancel в модалке сброса")
    def click_reset_cancel_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Cancel и (опционально) ждёт её исчезновения."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Cancel"):
            self._click(self.reset_cancel_btn, "Cancel в модалке сброса")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Cancel"):
                self.reset_cancel_btn.should(be.hidden)

        return self

    @allure.step("Нажатие кнопки Confirm reset в модалке сброса")
    def click_reset_confirm_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Confirm reset и (опционально) ждёт её исчезновения."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Confirm reset"):
            self._click(self.reset_confirm_btn, "Confirm reset")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения кнопки Confirm reset"):
                self.reset_confirm_btn.should(be.hidden)

        return self

    @allure.step("Нажатие кнопки Next")
    def click_next_btn(self):
        """Даёт время на рендер модалки и кликает по кнопке Next."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке Next"):
            self._click(self.next_btn, "Next")

        return self

    @allure.step("Закрытие Error Modal")
    def close_error_modal(self):
        """Кликает по кнопке закрытия Error Modal и проверяет её исчезновение."""
        with allure.step("Ожидаем синхронизации данных модалки"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке закрытия Error Modal"):
            self._click(self.close_modal_error_btn, "Закрытие Error Modal")

        with allure.step("Проверяем, что Error Modal исчезла"):
            self.error_modal_overlay.should(be.hidden)

        return self

    @allure.step("Нажатие на карточку")
    def click_card(self, card_number: int, skip_button_check: bool = False):
        """Кликает по выбранной карточке и проверяет появление ожидаемой кнопки.

        Args:
            card_number: Номер карточки (1-5).
            skip_button_check: Если True — пропускает проверку кнопки ТОЛЬКО для карты 4.
        """
        with allure.step(f"Нажатие на карточку {card_number}"):
            cards_config = {
                1: {"locator": self.card_1, "expected_button": "cancel_btn"},
                2: {"locator": self.card_2, "expected_button": "cancel_btn"},
                3: {"locator": self.card_3, "expected_button": "cancel_btn"},
                4: {"locator": self.card_4, "expected_button": "start_config_btn"},
                5: {"locator": self.card_5, "expected_button": "cancel_btn"},
            }

            assert card_number in cards_config, (
                f"Неверный номер карты: {card_number}. Ожидается 1-5"
            )

            config = cards_config[card_number]
            self._click_and_verify_card(
                config["locator"], 
                f"Card {card_number}", 
                config["expected_button"],
                skip_button_check=skip_button_check
            )

        return self

    @allure.step("Открытие карты на редактирование")
    def click_edit_card(self, card_number: int):
        """Кликает по заполненной карте для открытия её в режиме редактирования."""
        with allure.step(f"Открытие карты {card_number} на редактирование"):
            cards_config = {
                1: self.card_1,
                2: self.card_2,
                3: self.card_3,
                4: self.card_4,
                5: self.card_5,
            }

            assert card_number in cards_config, (
                f"Неверный номер карты: {card_number}. Ожидается 1-5"
            )

            self._click(cards_config[card_number], f"Card {card_number}")
            self.card_modal_container.should(be.visible)

        return self

    @allure.step("Нажатие кнопки CASSANDRA LAUNCH")
    def click_cassandra_btn(self, wait_for_launch: bool = False):
        """Кликает по кнопке запуска миссии.

        Args:
            wait_for_launch: Если True, ожидает появления launch_container после клика.
        """
        with allure.step("Ожидаем синхронизации данных перед запуском"):
            self.wait_for_data_sync(0.5)

        with allure.step("Кликаем по кнопке CASSANDRA LAUNCH"):
            self._click(self.cassandra_launch_btn, "CASSANDRA LAUNCH")

        if wait_for_launch:
            with allure.step("Ожидаем появления контейнера запуска"):
                self.wait_for_data_sync(2)
                self.launch_container.should(be.visible)

        return self

    @allure.step("Нажатие кнопки Confirm")
    def click_confirm_btn(self, check_disappeared: bool = True):
        """Даёт время на рендер модалки, кликает по кнопке Confirm и (опционально) ждёт исчезновения модалки сброса."""
        with allure.step("Кликаем по кнопке Confirm"):
            self._click(self.reset_confirm_btn, "Confirm")

        if check_disappeared:
            with allure.step("Ожидаем исчезновения модалки сброса"):
                self.reset_modal_container.should(be.hidden)

        return self

    # endregion

    # ========================================================================
    # region 3️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 1
    # ========================================================================
    @allure.step("Заполнение поля Arrival System")
    def select_arrival_system(self, system_name: str):
        """Открывает селект-поле Arrival System и выбирает звезду по значению."""
        with allure.step("Кликаем по полю Arrival System"):
            self.modal_card_1_system_select.click()

        with allure.step(f"Выбираем звезду '{system_name}' из списка"):
            self.modal_card_1_system_select.element(
                f'option[value="{system_name}"]'
            ).click()
            self.modal_body.click()

        return self

    @allure.step("Заполнение поля Arrival Planet")
    def select_arrival_planet(self, planet_name: str):
        """Открывает селект-поле Arrival Planet и выбирает планету по тексту."""
        with allure.step("Кликаем по полю Arrival Planet"):
            self.modal_card_1_planet_select.click()
            self.modal_body.click()

        with allure.step(f"Выбираем планету '{planet_name}' из списка"):
            browser.element(f"//option[text()='{planet_name}']").click()

        return self

    @allure.step("Изменение Arrival System в режиме редактирования")
    def edit_arrival_system(self, system_name: str):
        """Открывает селект-поле Arrival System и выбирает звезду в режиме редактирования."""
        with allure.step(f"Изменение Arrival System на '{system_name}'"):
            self.modal_card_1_system_select.should(be.visible).should(be.enabled)
            self.wait_for_data_sync(0.5)
        
            self.modal_card_1_system_select.click()
        
            option = self.modal_card_1_system_select.element(f'option[value="{system_name}"]')
            option.should(be.present)
            option.click()
            self.modal_body.click()

        return self

    @allure.step("Изменение Arrival Planet в режиме редактирования")
    def edit_arrival_planet(self, planet_name: str):
        """Открывает селект-поле Arrival Planet и выбирает планету по тексту в режиме редактирования."""
        with allure.step(f"Изменение Arrival Planet на '{planet_name}'"):
            self.modal_card_1_planet_select.should(be.visible).should(be.enabled)
            self.wait_for_data_sync(0.5)

            self.modal_card_1_planet_select.click()
            self.modal_body.click()
        
            browser.element(f"//option[text()='{planet_name}']").click()

        return self

    # endregion

    # ========================================================================
    # region 4️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 2
    # ========================================================================
    @allure.step("Выбор директивы миссии")
    def click_directive(
        self,
        orbital: bool = False,
        expedition: bool = False,
        colonization: bool = False,
    ):
        """Кликает по выбранной директиве и проверяет её выделение."""
        directives = {
            "ORBITAL": (self.modal_card_2_type_orbital, orbital),
            "EXPEDITION": (self.modal_card_2_type_expedition, expedition),
            "COLONIZATION": (self.modal_card_2_type_colonization, colonization),
        }

        selected = [name for name, (_, is_selected) in directives.items() if is_selected]

        with allure.step(f"Выбор директивы: {selected[0] if selected else 'НЕ УКАЗАНА'}"):
            assert len(selected) == 1, (
                f"Выбрано {len(selected)} директив: {selected}. "
                "Необходимо передать True ровно в один аргумент."
            )

            directive_name = selected[0]
            locator, _ = directives[directive_name]
            self._click_and_verify_directive(locator, directive_name)

        return self

    @allure.step("Изменение директивы миссии в режиме редактирования")
    def click_edit_directive(
        self,
        orbital: bool = False,
        expedition: bool = False,
        colonization: bool = False,
    ):
        """Кликает по выбранной директиве в режиме редактирования."""
        with allure.step("Подготовка директив к взаимодействию"):
            self.modal_card_2_type_orbital.should(be.visible)
            self.wait_for_data_sync(0.5)

        directives = {
            "ORBITAL": (self.modal_card_2_type_orbital, orbital),
            "EXPEDITION": (self.modal_card_2_type_expedition, expedition),
            "COLONIZATION": (self.modal_card_2_type_colonization, colonization),
        }

        selected = [name for name, (_, is_selected) in directives.items() if is_selected]

        with allure.step(f"Выбор директивы: {selected[0] if selected else 'НЕ УКАЗАНА'}"):
            assert len(selected) == 1, (
                f"Выбрано {len(selected)} директив: {selected}. "
                "Необходимо передать True ровно в один аргумент."
            )

            directive_name = selected[0]
            locator, _ = directives[directive_name]
            self._click_and_verify_directive(locator, directive_name)

        return self  

    # endregion

    # ========================================================================
    # region 5️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 3
    # ========================================================================
    @allure.step("Заполнение поля Drive Type")
    def select_drive_type(self, drive_name: str):
        """Открывает селект-поле Drive Type и выбирает двигатель по тексту."""
        with allure.step("Кликаем по полю Drive Type"):
            self.modal_card_3_engine_select.click()

        with allure.step(f"Выбираем двигатель '{drive_name}' из списка"):
            browser.element(f"//option[text()='{drive_name}']").click()
            self.modal_body.click()

        return self

    @allure.step("Изменение Drive Type в режиме редактирования")
    def edit_drive_type(self, drive_name: str):
        """Открывает селект-поле Drive Type и выбирает двигатель по тексту в режиме редактирования."""
        with allure.step(f"Изменение Drive Type на '{drive_name}'"):
            self.modal_card_3_engine_select.should(be.visible).should(be.enabled)
            self.wait_for_data_sync(0.5)

            self.modal_card_3_engine_select.click()
            browser.element(f"//option[text()='{drive_name}']").click()
            self.modal_body.click()

        return self

    # endregion

    # ========================================================================
    # region 6️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 4
    # ========================================================================
    @allure.step("Нажатие кнопки Start Configuration")
    def click_start_config_btn(self):
        """Кликает по кнопке Start Configuration и ожидает появления кнопки Next."""
        with allure.step("Кликаем по кнопке Start Configuration"):
            self._click(self.modal_card_4_start_config_btn, "Start Configuration")

        with allure.step("Ожидаем появления кнопки Next"):
            self.next_btn.should(be.visible)

        return self

    @allure.step("Выбор орба конфигурации")
    def click_config_orb(self, orb_name: str):
        """Выбирает орб конфигурации на Карте 4.

        Args:
            orb_name: Короткое имя орба с подчёркиваниями (например, sensors_basic, shields_minimal).
        """
        data_wm_id = f"mc-modal-card4-orb-{orb_name.replace('_', '-')}"

        with allure.step(f"Кликаем по орбу: {orb_name} (data-wm-id='{data_wm_id}')"):
            orb_element = browser.element(f"[data-wm-id='{data_wm_id}']")
            self._click(orb_element, f"Орб {orb_name}")

        return self

    @allure.step("Выбор орба конфигурации в режиме редактирования")
    def edit_config_orb(self, orb_name: str):
        """Выбирает орб конфигурации на Карте 4 в режиме редактирования.

        Args:
            orb_name: Короткое имя орба с подчёркиваниями (например, sensors_basic, shields_minimal).
        """
        with allure.step("Подготовка орбов конфигурации к взаимодействию"):
            browser.element("[data-wm-id*='mc-modal-card4-orb-']").should(be.visible)
            self.wait_for_data_sync(0.5)

        data_wm_id = f"mc-modal-card4-orb-{orb_name.replace('_', '-')}"

        with allure.step(f"Кликаем по орбу: {orb_name} (data-wm-id='{data_wm_id}')"):
            orb_element = browser.element(f"[data-wm-id='{data_wm_id}']")
            self._click(orb_element, f"Орб {orb_name} (edit mode)")

        return self 
    
    # endregion

    # ========================================================================
    # region 7️⃣ 🗂️ ПОЛЯ И КНОПКИ КАРТЫ 5
    # ========================================================================
    @allure.step("Клик по зоне расчёта траектории")
    def click_trajectory_zone(self):
        """Кликает по зоне расчёта траектории и ждёт завершения анимации."""
        with allure.step("Кликаем по зоне расчёта траектории"):
            self._click(self.modal_card_5_trajectory_zone, "Trajectory Zone")

        with allure.step("Ожидаем завершения расчёта траектории (6 сек)"):
            self.wait_for_data_sync(6)

        return self

    # endregion

    # ========================================================================
    # region 8️⃣ ✅ ПРОВЕРКИ СОСТОЯНИЙ
    # ========================================================================
    @allure.step("Проверка наличия CSS класса у элемента")
    def verify_element_has_class(
        self, element, expected_class: str, check_parent: bool = False
    ):
        """Универсальная проверка наличия CSS класса у элемента.

        Args:
            element: Selene элемент.
            expected_class: Имя класса, например 'directive-selected' или 'active'.
            check_parent: Если True, проверяет класс у родительского элемента (для орбов).
        """
        target_element = element.element("..") if check_parent else element
        target_element.should(have.css_class(expected_class))

        return self

    @allure.step("Проверка стрелки спидометра")
    def verify_speed_needle_by_speed(
        self,
        speed: float,
        tolerance: float = 5.0,
        timeout: float = 5.0,
    ):
        """Проверяет угол стрелки спидометра по переданной скорости.

        Args:
            speed: Скорость двигателя в долях c (например, 0.3, 0.5, 0.8).
            tolerance: Допуск в градусах (по умолчанию ±5°).
            timeout: Максимальное время ожидания (по умолчанию 5 сек).
        """
    
        SPEEDOMETER_MAX_SPEED = 0.9
        SPEEDOMETER_MAX_ANGLE = 270

        speed = float(speed)
        expected_angle = speed * (SPEEDOMETER_MAX_ANGLE / SPEEDOMETER_MAX_SPEED)

        with allure.step(f"Проверяем угол стрелки: ожидается {speed}c ({expected_angle}°)"):
            deadline = time.time() + timeout
            last_transform = None
            last_actual_angle = None

            while time.time() < deadline:
                transform = browser.driver.execute_script(
                    "const el = document.querySelector("
                    "  '[data-wm-id=\"mc-modal-card3-speed-needle\"]');"
                    "return el ? window.getComputedStyle(el).transform : null;"
                )
                last_transform = transform

                if transform and transform != "none":
                    try:
                        values = (
                            transform.replace("matrix(", "").replace(")", "").split(",")
                        )
                        a = float(values[0].strip())
                        b = float(values[1].strip())
                        actual_angle = math.degrees(math.atan2(b, a))
                        if actual_angle < 0:
                            actual_angle += 360
                        last_actual_angle = actual_angle

                        diff = abs(actual_angle - expected_angle)
                        if diff > 180:
                            diff = 360 - diff

                        if diff <= tolerance:
                            return self
                    except (ValueError, IndexError):
                        pass

                self.wait_for_data_sync(0.2)

            raise AssertionError(
                f"Speed needle did not reach expected angle within {timeout}s. "
                f"Expected: {expected_angle}° (for {speed}c), "
                f"Actual: {last_actual_angle}, Transform: {last_transform}"
            )

    @allure.step("Проверка пересчета значений Карты 1 (CIS, Distance, Flight Time)")
    def verify_card_1_totals(
        self, expected_cis: str, expected_distance: str, expected_flight_time: str
    ):
        """Проверяет точные значения CIS, Distance и Flight Time в модалке Карты 1.

        Args:
            expected_cis: Ожидаемое значение CIS (например, "78.8%").
            expected_distance: Ожидаемое значение дистанции (например, "11.9 ly").
            expected_flight_time: Ожидаемое время полета (например, "27 years 5 months").
        """
        self.verify_text(self.modal_card_1_cis_value, expected_cis)
        self.verify_text(self.modal_card_1_distance_value, expected_distance)
        self.verify_text(self.modal_card_1_flight_time_value, expected_flight_time)

        return self

    @allure.step("Проверка пересчета итоговых значений (Speed и Success)")
    def verify_card_4_totals(self, expected_speed: str, expected_success: str):
        """Проверяет видимость контейнера итогов и точные значения Speed и Success.

        Args:
            expected_speed: Ожидаемое значение скорости.
            expected_success: Ожидаемое значение успеха.
        """
        self.verify_element_visibility({self.modal_card_4_total_container: "visible"})
        self.verify_text(self.modal_card_4_total_speed, expected_speed)
        self.verify_text(self.modal_card_4_total_success, expected_success)

        return self

    @allure.step("Проверка итоговых данных Карты 5 (Speed, Time, Success)")
    def verify_card_5_data(
        self, expected_speed: str, expected_time: str, expected_success: str
    ):
        """Проверяет видимость контейнера итогов и точные значения Speed, Time и Success.

        Args:
            expected_speed: Ожидаемое значение скорости.
            expected_time: Ожидаемое время полета.
            expected_success: Ожидаемое значение успеха.
        """
        self.verify_element_visibility({self.modal_card_5_data_block: "visible"})
        self.verify_text(self.modal_card_5_speed_value, expected_speed)
        self.verify_text(self.modal_card_5_time_value, expected_time)
        self.verify_text(self.modal_card_5_success_value, expected_success)

        return self

    @allure.step("Пропускаем анимацию и видео через sessionStorage")
    def skip_animation_and_video(self):
        """Пропускает анимацию и видео через sessionStorage."""
        browser.execute_script("""
            sessionStorage.setItem('missionLaunched', 'true');
        """)

        self.click_refresh_page()
        self.wait_for_data_sync(2)
        self.launch_container.should(be.visible)

        return self

    @allure.step("Проверка наличия опций в селекте")
    def verify_select_options(self, select_element, expected_options: list[str]):
        """Проверяет, что в выпадающем списке есть все ожидаемые опции."""
        with allure.step(f"Ожидаемые опции: {expected_options}"):
            for option in expected_options:
                select_element.should(have.text(option))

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

    @allure.step("Проверка содержимого sessionStorage")
    def verify_session_storage_content(self, key_name: str, expected_data: dict):
        """Проверяет, что в sessionStorage по указанному ключу хранятся ожидаемые данные.

        Args:
            key_name: Имя ключа в sessionStorage.
            expected_data: Словарь с ожидаемыми данными.
        """
        with allure.step(f"Проверяем данные ключа '{key_name}'"):
            actual_value = browser.driver.execute_script(f"return sessionStorage.getItem('{key_name}');")

            assert actual_value is not None, (
                f"Key '{key_name}' not found in sessionStorage. Expected data: {expected_data}"
            )

            actual_data = json.loads(actual_value)

            assert actual_data == expected_data, (
                f"SessionStorage content mismatch for key '{key_name}'. "
                f"Expected: {expected_data}, Actual: {actual_data}"
            )

        return self

    # endregion

    # ========================================================================
    # region 9️⃣ 🛠️ ХЕЛПЕРЫ
    # ========================================================================
    def fill_card_1(self, system_name: str, planet_name: str):
        """Полностью заполняет Карточку 1 (позитивный сценарий)."""

        self.click_plan_mission_btn()
        self.click_card(1)
        self.select_arrival_system(system_name)
        self.select_arrival_planet(planet_name)
        self.click_accept_btn()

        return self

    def fill_card_2(self, directive: str):
        """Полностью заполняет Карточку 2 (позитивный сценарий)."""

        self.click_card(2)

        directive = directive.lower()
        assert directive in ["orbital", "expedition", "colonization"], (
            f"Unknown directive: '{directive}'. Choose from 'orbital', 'expedition', 'colonization'."
        )

        if directive == "orbital":
            self.click_directive(orbital=True)
        elif directive == "expedition":
            self.click_directive(expedition=True)
        elif directive == "colonization":
            self.click_directive(colonization=True)

        self.click_accept_btn()

        return self

    def fill_card_3(self, drive_name: str):
        """Полностью заполняет Карточку 3 (позитивный сценарий)."""

        self.click_card(3)
        self.select_drive_type(drive_name)
        self.click_accept_btn()

        return self

    def fill_card_4(
        self,
        sensors: str,
        shields: str,
        control: str,
    ):
        """Полностью заполняет Карту 4 (позитивный сценарий).
        Включает нажатие на карточку, Start Configuration, выбор трёх орбов и Accept.

        Args:
            sensors: sensors_basic | sensors_standard | sensors_deep
            shields: shields_minimal | shields_medium | shields_full
            control: control_programmed | control_adaptive | control_ai
        """

        self.click_card(4)
        self.click_start_config_btn()

        self.click_config_orb(sensors)
        self.click_next_btn()

        self.click_config_orb(shields)
        self.click_next_btn()

        self.click_config_orb(control)
        self.click_accept_btn()

        return self

    def fill_card_5(self):
        """Полностью заполняет Карту 5 (позитивный сценарий)."""

        self.click_card(5)
        self.click_trajectory_zone()
        self.click_accept_btn()
        return self

    # endregion

    # ========================================================================
    # region 1️⃣0️⃣ 🔒 ПРИВАТНЫЕ МЕТОДЫ
    # ========================================================================
    def _click_and_verify_card(
        self,
        card_element,
        card_name: str,
        expected_button: str = "cancel",
        skip_button_check: bool = False,
    ):
        
        """Клик по карточке и проверка появления ожидаемой кнопки.

        Args:
            card_element: Элемент карточки для клика.
            card_name: Имя карточки для логов.
            expected_button: Какую кнопку проверять после клика.
            skip_button_check: Если True и это карта 4 — пропускает проверку кнопки Start.
        """

        self._click(card_element, card_name)

        if skip_button_check and expected_button == "start_config_btn":
            return

        if expected_button == "start_config_btn":
            button_element = self.modal_card_4_start_config_btn
        else:
            button_element = self.cancel_btn

        button_element.should(be.visible)

    def _click_and_verify_directive(self, directive_element, directive_name: str):
        """Кликает по директиве и проверяет её выделение."""
        self._click(directive_element, directive_name)
        directive_element.element(".route-circle-card-1").should(
            have.css_class("directive-selected")
        )

    # endregion
