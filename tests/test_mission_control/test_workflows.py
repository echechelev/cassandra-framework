import allure
import pytest

from tests import data


@allure.id("CAS-11")
@allure.title("🚫 Отмена каскадного сброса карточек")
@allure.label("owner", "Evgeniy Chechelev")
@allure.label("feature", "mission-control")
@pytest.mark.regress
@pytest.mark.mission_control
@pytest.mark.errors_ui
@pytest.mark.skip('Пока пропускаем!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
def test_cancel_cascade_reset_of_cards(mission_control):
    """
    Сценарий:
    1. Перейти на страницу 'Mission control'.
    2. Нажать на кнопку "Plan Mission".
    3. Заполнить все Карты 1-5.
    4. Открыть Карту 1 и изменить поле "ARRIVAL PLANET".
    5. Нажать на кнопку "Save".
    6. В открывшемся модальном окне, нажать на кнопку "CANCEL"
    7. На форме заполнения Карты 1, нажать на кнопку "CANCEL"
    8. Проверить: Карты 1-5 сохраняют значения.
    9. Кнопка "CASSANDRA", остается активной.
    """

    # 🎬 ARRANGE
    mission_control.fill_card_1(
        system_name=data.TRAPPIST_1_NAME_MC,
        planet_name=data.TRAPPIST_1H_NAME_MC,
    )
    mission_control.fill_card_2(directive=data.DIRECTIVE_ORBITAL)
    mission_control.fill_card_3(drive_name=data.DRIVE_ANTIMATTER)
    mission_control.fill_card_4(
        sensors="sensors_deep",
        shields="shields_full",
        control="control_ai",
    )
    mission_control.fill_card_5()

    # ⚡ ACT
    mission_control.click_cards(card_1=True)
    mission_control.select_arrival_planet(
        data.TRAPPIST_1G_NAME_MC,
    )
    mission_control.click_save_btn(check_disappeared=False)
    mission_control.click_reset_cancel_btn()
    mission_control.click_cancel_btn()

    # ✅ ASSERT
    mission_control.verify_text(
        {
            mission_control.card_1_planet_name: data.TRAPPIST_1H_NAME,
            mission_control.card_2_directive_name: data.DIRECTIVE_ORBITAL,
            mission_control.card_3_vessel_name: data.VESSEL_HORIZON,
            mission_control.card_4_configuration: "DEEP/FULL/AI",
            mission_control.card_5_planet_name: data.TRAPPIST_1H_NAME,
        }
    )
    mission_control.verify_button_state(
        mission_control.cassandra_launch_btn, is_enabled=True
    )


#- **CAS-11: Отмена каскадного сброса карточек**

#- Переход: Перейти на страницу mission-control.html.

#- Действие: Нажать "Plan Mission". Заполнить все 5 карточек, открыть Карту 1, изменить планету, в Reset Confirm Modal нажать "Cancel", нажать "Cancel" на форме заполнения Карты 1.

#- Ожидаемый результат: 
  
#- Модалка карты 1 и форма Карты 1 закрываются.
    
#- Данные Карты 1 не изменяются.
    
#- Зависимые карточки 2-5 сохраняют данные.
    
#- Кнопка CASSANDRA остаётся активной.

### test_interactions.py — Взаимодействие с элементами интерфейса