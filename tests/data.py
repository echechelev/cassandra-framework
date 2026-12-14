import json
from pathlib import Path

# ==========================================
# 📂 Настройка путей и загрузка данных
# ==========================================

USERS_FILE = Path(__file__).parent / "users.json"

with open(USERS_FILE, "r", encoding="utf-8") as f:
    USERS = json.load(f)

# ==========================================
# 🌐 URL-АДРЕСА (URLs)
# ==========================================

# Аутентификация и вход
INDEX_URL = "index.html"
SIGNUP_URL = "signup.html"
LOGIN_URL = "login.html"
ACCESS_RESTORATION_URL = "access-restoration.html"

# Основные страницы навигации
DASHBOARD_URL = "dashboard.html"
GALAXY_MAP_URL = "galaxy-map.html"
FLIGHT_CALC_URL = "flight-calc.html"
CIS_INDEX_TABLE_URL = "cis-index-table.html"
MISSION_CONTROL_URL = "mission-control.html"
CASSANDRA_SEETTINGS_URL = "settings.html"

# Звёздные системы и Чёрная дыра
STAR_SYSTEM_URL = {
    "no-star": "star-system.html",
    "sun": "star-system.html?star=sun",
    "alpha-centauri-a": "star-system.html?star=alpha-centauri-a",
    "epsilon-eridani": "star-system.html?star=epsilon-eridani",
    "tau-ceti": "star-system.html?star=tau-ceti",
    "teegarden": "star-system.html?star=teegarden",
    "trappist-1": "star-system.html?star=trappist-1",
}

# Звёзды и Чёрная дыра для Star Info
STAR_INFO_URL = {
    "sun": "star-info.html?star=sun",
    "alpha-centauri-a": "star-info.html?star=alpha-centauri-a",
    "epsilon-eridani": "star-info.html?star=epsilon-eridani",
    "tau-ceti": "star-info.html?star=tau-ceti",
    "teegarden": "star-info.html?star=teegarden",
    "trappist-1": "star-info.html?star=trappist-1",
    "sagittarius-a": "star-info.html?star=sagittarius-a",
    "no-star": "star-info.html",  
}

# Солнечная система 
PLANET_URL_SUN = {
    "mercury": "planet.html?star=sun&planet=mercury",
    "venus": "planet.html?star=sun&planet=venus",
    "earth": "planet.html?star=sun&planet=earth",
    "mars": "planet.html?star=sun&planet=mars",
    "uranus": "planet.html?star=sun&planet=uranus",
    "neptune": "planet.html?star=sun&planet=neptune",
    "no-planet": "planet.html"
}

# Альфа Центавра А / Проксима 
PLANET_URL_ALPHA_CENTAURI_A = {
    "proxima-b": "planet.html?star=alpha-centauri-a&planet=proxima-b",
    "proxima-c": "planet.html?star=alpha-centauri-a&planet=proxima-c",
    "proxima-d": "planet.html?star=alpha-centauri-a&planet=proxima-d",
}

# Тау Кита 
PLANET_URL_TAU_CETI = {
    "tau-ceti-e": "planet.html?star=tau-ceti&planet=tau-ceti-e",
    "tau-ceti-f": "planet.html?star=tau-ceti&planet=tau-ceti-f",
    "tau-ceti-g": "planet.html?star=tau-ceti&planet=tau-ceti-g",
    "tau-ceti-h": "planet.html?star=tau-ceti&planet=tau-ceti-h",
}

# Эпсилон Эридана 
PLANET_URL_EPSILON_ERIDANI = {
    "epsilon-eridani-c": "planet.html?star=epsilon-eridani&planet=epsilon-eridani-c",
}

# Звезда Тигардена 
PLANET_URL_TEEGARDEN = {
    "teegarden-b": "planet.html?star=teegarden&planet=teegarden-b",
    "teegarden-c": "planet.html?star=teegarden&planet=teegarden-c",
}

# TRAPPIST-1 
PLANET_URL_TRAPPIST_1 = {
    "trappist-1b": "planet.html?star=trappist-1&planet=trappist-1b",
    "trappist-1c": "planet.html?star=trappist-1&planet=trappist-1c",
    "trappist-1d": "planet.html?star=trappist-1&planet=trappist-1d",
    "trappist-1e": "planet.html?star=trappist-1&planet=trappist-1e",
    "trappist-1f": "planet.html?star=trappist-1&planet=trappist-1f",
    "trappist-1g": "planet.html?star=trappist-1&planet=trappist-1g",
    "trappist-1h": "planet.html?star=trappist-1&planet=trappist-1h",
}

# Негативные сценарии (для test_errors.py)
PLANET_URL_INVALID = {
    "no-params": "planet.html",
    "no-planet": "planet.html?star=sun",
    "no-star": "planet.html?planet=earth",
    "empty-planet": "planet.html?star=sun&planet=",
    "unknown-planet": "planet.html?star=sun&planet=pluto",
    "unknown-star": "planet.html?star=kepler-442&planet=kepler-442b",
}

# ==========================================
# 👨‍🚀 ДАННЫЕ ПОЛЬЗОВАТЕЛЕЙ (User Data)
# ==========================================

# Загруженные из JSON
USER_AURORA = USERS["users"]["AURORA"]
USER_ORION = USERS["users"]["ORION"]

# Nova — захардкожена в системе
USER_NOVA = {
    "callsign": "NOVA",
    "full_name": "Nova",
    "role": "ENGINEER",
    "role_icon": "⚙️",
    "function": "Systems Engineering",
    "access_level": "3",
    "id": "512-3A",
    "access_code": "QUASAR_5",
    "recovery_cipher": "COMETA",
}

# Knopa — предсуществующий системный пользователь (Восстановление)
USER_KNOPA = {
    "callsign": "KNOPA",
    "full_name": "Knopa",
    "role": "PILOT",
    "role_icon": "✈️",
    "function": "Flight Operations",
    "access_level": "1",
    "id": "769-1A",
    "access_code": "AERO_99", 
    "recovery_cipher": "AERO", 
}

# ==========================================
# 📡 ПОЗЫВНЫЕ (Callsigns)
# ==========================================
CALLSIGN_KNOPA = 'KNOPA'
CALLSIGN_NOVA = 'NOVA'
CALLSIGN_AURORA = USERS["users"]["AURORA"]["callsign"]
CALLSIGN_ORION = USERS["users"]["ORION"]["callsign"]
CALLSIGN_MIN_VALID_4_CHARS = "ABCD"

# ==========================================
# 👤 ОТОБРАЖАЕМЫЕ ИМЕНА В ТЕЛЕМЕТРИИ (Telemetry Names)
# ==========================================
TELEMETRY_NAME_KNOPA = 'KNOPA'
TELEMETRY_NAME_AURORA = 'AURORA'
TELEMETRY_NAME_NOVA = 'NOVA'
TELEMETRY_NAME_ORION = 'ORION'

# ==========================================
# 👤 ИМЕНА ОПЕРАТОРОВ (Names)
# ==========================================
NAME_KNOPA = 'Knopa'
NAME_NOVA = 'Nova'
NAME_AURORA = 'Aurora'
NAME_ORION = 'Orion'
NAME_IVAN = 'Ivan'  
FULL_BNAME_MIN_VALID_4_CHARS = "ABCD"

# ==========================================
# 🔐 ДАННЫЕ АУТЕНТИФИКАЦИИ (Authentication)
# ==========================================

# Access Codes
ACCESS_CODE_KNOPA = 'AERO_99'
ACCESS_CODE_NOVA = 'QUASAR_5'
ACCESS_CODE_AURORA = USERS["users"]["AURORA"]["access_code"]
ACCESS_CODE_ORION = USERS["users"]["ORION"]["access_code"]
ACCESS_CODE_MIN_VALID_4_CHARS = "ABCD"

# Recovery Ciphers
RECOVERY_CIPHER_NOVA = 'COMETA'
RECOVERY_CIPHER_KNOPA = 'AERO'
RECOVERY_CIPHER_MIN_VALID_4_CHARS = "ABCD"

# Тестовые данные (невалидные)
ACCESS_CODE_TOO_SHORT_3_CHARS = "ABC"
ACCESS_CODE_WRONG = 'WRONG_CODE'
CALLSIGN_WRONG = 'IVAN'  
CALLSIGN_TOO_SHORT_3_CHARS = "ABC"
FULL_NAME_TOO_SHORT_3_CHARS = "ABC"
RECOVERY_CIPHER_TOO_SHORT_3_CHARS = "ABC"
RECOVERY_CIPHER_WRONG = 'WRONG'
SQL_INJECTION_PAYLOAD = "' OR '1'='1'"

# ==========================================
# 🎖️ РОЛИ И ФУНКЦИИ (Roles & Functions)
# ==========================================

# Роли (значения для select на форме регистрации)
ROLE_COMMANDER = 'COMMANDER'
ROLE_SPECIALIST = 'SPECIALIST'
ROLE_ENGINEER = 'ENGINEER'
ROLE_PILOT = 'PILOT'

# Отображаемые роли (текст в сводке на Шаге 3)
ROLE_DISPLAY_COMMANDER = '🏅 Commander'
ROLE_DISPLAY_SPECIALIST = '🛰️ Specialist'
ROLE_DISPLAY_ENGINEER = '⚙️ Engineer'
ROLE_DISPLAY_PILOT = '✈️ Pilot'

# Функции операторов
FUNCTION_COMMANDER = 'Command & Strategy'
FUNCTION_PILOT = 'Flight Operations'
FUNCTION_SPECIALIST = 'Comms & Diagnostics'
FUNCTION_ENGINEER = 'Systems Engineering'

# Уровни доступа (автоматически присваиваются по роли)
ACCESS_LEVEL_COMMANDER = '1'
ACCESS_LEVEL_SPECIALIST = '2'
ACCESS_LEVEL_ENGINEER = '3'

# ID оператора NOVA (захардкожен в системе)
OPERATOR_ID_NOVA = '512-3A'
OPERATOR_ID_KNOPA = '769-1A'

# ==========================================
# 🎖️ ОТОБРАЖАЕМЫЕ РОЛИ В ИНФО-ПАНЕЛЯХ (Info Panel Roles)
# ==========================================
INFO_PANEL_ROLE_COMMANDER = 'COMMANDER'
INFO_PANEL_ROLE_SPECIALIST = 'SPECIALIST'
INFO_PANEL_ROLE_ENGINEER = 'ENGINEER'
INFO_PANEL_ROLE_PILOT = 'PILOT'

# ==========================================
# 🌌 ПЛАНЕТЫ СОЛНЕЧНОЙ СИСТЕМЫ (Solar System Planets)
# ==========================================

# Общий статус исследования планет
PLANET_EXPLORATION_STATUS = 'BEYOND REACH — Physical landing currently'

# 🌑 Меркурий
MERCURY_ID = 'planet-mercury-btn'
MERCURY_CALC_SELECT = 'Mercury'
MERCURY_NAME = 'MERCURY'
MERCURY_MASS = '0.055 M⊕'
MERCURY_PLANETARY_PROFILE = 'The smallest planet in the'
MERCURY_EXPLORATION_STATUS = 'NO LANDINGS — Multiple flybys'

# 🌟 Венера
VENUS_ID = 'planet-venus-btn'
VENUS_CALC_SELECT = 'Venus'
VENUS_NAME = 'VENUS'
VENUS_CIS_DESCRIPTION = 'Planet is unsuitable for colonization.'
VENUS_CIS_WARNING = 'CRITICAL: Zero magnetic shielding leaves surface'

# 🌍 Земля
EARTH_ID = 'planet-earth-btn'
EARTH_CALC_SELECT= 'earth'
EARTH_NAME = 'EARTH'
EARTH_CSS_CLASS = 'planet-icon.planet-earth'
EARTH_COLOR = '#4da6ff'

# 🔴 Марс
MARS_ID = 'planet-mars-btn'
MARS_CALC_SELECT = 'mars'
MARS_NAME = 'MARS'

# 🧊 Уран
URANUS_ID = 'planet-uranus-btn'
URANUS_CALC_SELECT = 'uranus'
URANUS_NAME = 'URANUS'


# 🌊 Нептун
NEPTUNE_ID = 'planet-neptune-btn'
NEPTUNE_CALC_SELECT = 'neptune'
NEPTUNE_NAME = 'NEPTUNE'

# ==========================================
# 🌠 ПЛАНЕТЫ АЛЬФЫ ЦЕНТАВРА (Alpha Centauri Planets)
# ==========================================

# 🪐 Проксима B
PROXIMA_B_ID = 'planet-proxima-b-btn'
PROXIMA_B_CALC_SELECT = 'proxima-b'
PROXIMA_B_NAME = 'PROXIMA B'
PROXIMA_B_NAME_MC = 'Proxima b'
PROXIMA_B_MASS = '~1.2 M⊕'
PROXIMA_B_PLANETARY_PROFILE = 'The closest known exoplanet'

# 🔵 Проксима C
PROXIMA_C_ID = 'planet-proxima-c-btn'
PROXIMA_C_CALC_SELECT = 'proxima-c'
PROXIMA_C_NAME = 'PROXIMA C'
PROXIMA_C_NAME_MC = 'Proxima c'


# 🌑 Проксима D
PROXIMA_D_ID = 'planet-proxima-d-btn'
PROXIMA_D_CALC_SELECT = 'proxima-d'
PROXIMA_D_NAME = 'PROXIMA D'
PROXIMA_D_NAME_MC = 'Proxima d'

# ==========================================
# 🟠 ПЛАНЕТЫ ЭПСИЛОН ЭРИДАНА (Epsilon Eridani Planets)
# ==========================================

# 🪐 Эпсилон Эридана C
EPSILON_ERIDANI_C_ID = 'planet-epsilon-eridani-c-btn'
EPSILON_ERIDANI_C_CALC_SELECT = 'epsilon-eridani-c'
EPSILON_ERIDANI_C_NAME = 'EPSILON ERIDANI C'
EPSILON_ERIDANI_C_NAME_MC = 'Epsilon Eridani c'
EPSILON_ERIDANI_C_MASS = '~248 M⊕'
EPSILON_ERIDANI_C_PLANETARY_PROFILE = 'A massive gas giant orbiting Epsilon Eridani'

# ==========================================
# 🌟 ПЛАНЕТЫ ТАУ КИТА (Tau Ceti Planets)
# ==========================================

#  Тау Кита e
TAU_CETI_E_ID = 'planet-tau-ceti-e-btn'
TAU_CETI_E_CALC_SELECT = 'tau-ceti-e'
TAU_CETI_E_NAME = 'TAU CETI E'
TAU_CETI_E_NAME_MC = 'Tau Ceti e'
TAU_CETI_E_MASS = '~4.29 M⊕'
TAU_CETI_E_PLANETARY_PROFILE = 'A super-Earth located in the habitable zone'


# 🌊 Тау Кита f
TAU_CETI_F_ID = 'planet-tau-ceti-f-btn'
TAU_CETI_F_CALC_SELECT = 'tau-ceti-f'
TAU_CETI_F_NAME = 'TAU CETI F'
TAU_CETI_F_NAME_MC = 'Tau Ceti f'

# 🧊 Тау Кита g
TAU_CETI_G_ID = 'planet-tau-ceti-g-btn'
TAU_CETI_G_CALC_SELECT = 'tau-ceti-g'
TAU_CETI_G_NAME = 'TAU CETI G'
TAU_CETI_G_NAME_MC = 'Tau Ceti g'

# ❄️ Тау Кита h
TAU_CETI_H_ID = 'planet-tau-ceti-h-btn'
TAU_CETI_H_CALC_SELECT = 'tau-ceti-h'
TAU_CETI_H_NAME = 'TAU CETI H'
TAU_CETI_H_NAME_MC = 'Tau Ceti h'

# ==========================================
# 🔴 ПЛАНЕТЫ ТИГАРДЕН (Teegarden Planets)
# ==========================================

# 🌑 Тигарден b
TEEGARDEN_B_ID = 'planet-teegarden-b-btn'
TEEGARDEN_B_CALC_SELECT = 'teegarden-b'
TEEGARDEN_B_NAME = 'TEEGARDEN B'
TEEGARDEN_B_NAME_MC = 'Teegarden b'
TEEGARDEN_B_MASS = '~1.05 M⊕'
TEEGARDEN_B_PLANETARY_PROFILE = 'One of the most Earth-like exoplanets'

#  Тигарден c
TEEGARDEN_C_ID = 'planet-teegarden-c-btn'
TEEGARDEN_C_CALC_SELECT = 'teegarden-c'
TEEGARDEN_C_NAME = 'TEEGARDEN C'
TEEGARDEN_C_NAME_MC = 'Teegarden c'

# ==========================================
#  ПЛАНЕТЫ TRAPPIST-1 (TRAPPIST-1 Planets)
# ==========================================

# 🔴 TRAPPIST-1 b
TRAPPIST_1B_ID = 'planet-trappist-1b-btn'
TRAPPIST_1B_CALC_SELECT = 'trappist-1b'
TRAPPIST_1B_NAME = 'TRAPPIST-1B'
TRAPPIST_1B_NAME_MC = 'TRAPPIST-1 b'
TRAPPIST_1B_MASS = '~1.02 M⊕'
TRAPPIST_1B_PLANETARY_PROFILE = 'The innermost known planet'

# 🟠 TRAPPIST-1 c
TRAPPIST_1C_ID = 'planet-trappist-1c-btn'
TRAPPIST_1C_CALC_SELECT = 'trappist-1c'
TRAPPIST_1C_NAME = 'TRAPPIST-1C'
TRAPPIST_1C_NAME_MC = 'TRAPPIST-1c'

#  TRAPPIST-1 d
TRAPPIST_1D_ID = 'planet-trappist-1d-btn'
TRAPPIST_1D_CALC_SELECT = 'trappist-1d'
TRAPPIST_1D_NAME = 'TRAPPIST-1D'
TRAPPIST_1D_NAME_MC = 'TRAPPIST-1d'

# 🌍 TRAPPIST-1 e
TRAPPIST_1E_ID = 'planet-trappist-1e-btn'
TRAPPIST_1E_CALC_SELECT = 'trappist-1e'
TRAPPIST_1E_NAME = 'TRAPPIST-1E'
TRAPPIST_1E_NAME_MC = 'TRAPPIST-1e'

# 🔵 TRAPPIST-1 f
TRAPPIST_1F_ID = 'planet-trappist-1f-btn'
TRAPPIST_1F_CALC_SELECT = 'trappist-1f'
TRAPPIST_1F_NAME = 'TRAPPIST-1F'
TRAPPIST_1F_NAME_MC = 'TRAPPIST-1f'

# 🧊 TRAPPIST-1 g
TRAPPIST_1G_ID = 'planet-trappist-1g-btn'
TRAPPIST_1G_CALC_SELECT = 'trappist-1g'
TRAPPIST_1G_NAME = 'TRAPPIST-1G'
TRAPPIST_1G_NAME_MC = 'TRAPPIST-1g'

# ⚪ TRAPPIST-1 h
TRAPPIST_1H_ID = 'planet-trappist-1h-btn'
TRAPPIST_1H_CALC_SELECT = 'trappist-1h'
TRAPPIST_1H_NAME = 'TRAPPIST-1H'
TRAPPIST_1H_NAME_MC = 'TRAPPIST-1h'

# ==============================================================
#  ДАННЫЕ ЗВЁЗД И ОБЪЕКТОВ (CSS Classes & Text & Classification)
# ==============================================================

# ️ Чёрная дыра (Стрелец A*)
SAGITTARIUS_A_CLASS = 'black-hole'
SAGITTARIUS_A_NAME = 'SAGITTARIUS A*'
SAGITTARIUS_A_TYPE = 'BLACK HOLE'
SAGITTARIUS_A_CLASSIFICATION = 'Supermassive Black Hole (SMBH)'
SAGITTARIUS_A_DESCRIPTION = 'This supermassive object acts as the gravitational anchor'

# ☀️ Солнце
SOL_CALC_ID_SYSTEM = 'sol'
SUN_CALC_SELECT = 'sun'
SUN_CLASS = 'sun'
SUN_NAME = 'SOL (THE SUN)'
SUN_TYPE = 'STAR'
SUN_CLASSIFICATION = 'G-type Yellow Dwarf'
SUN_DESCRIPTION = 'The central star of our planetary system'

# ⭐ Альфа Центавра А
ALPHA_CENTAURI_CALC_ID_SYSTEM = 'alpha'
ALPHA_CENTAURI_CALC_SELECT = 'alpha-centauri-a'
ALPHA_CENTAURI_CLASS = 'alpha'
ALPHA_CENTAURI_NAME = 'ALPHA CENTAURI A'
ALPHA_CENTAURI_NAME_MC = 'Alpha Centauri A'
ALPHA_CENTAURI_TYPE = 'STAR SYSTEM'
ALPHA_CENTAURI_CLASSIFICATION = 'Triple Star System' 
ALPHA_CENTAURI_DESCRIPTION = 'The closest star system to our Solar System'

# ⭐ Эпсилон Эридана
EPSILON_ERIDANI_CALC_ID_SYSTEM = 'epsilon'
EPSILON_ERIDANI_CALC_SELECT = 'epsilon-eridani'
EPSILON_ERIDANI_CLASS = 'epsilon'
EPSILON_ERIDANI_NAME = 'EPSILON ERIDANI'
EPSILON_ERIDANI_NAME_MC = 'Epsilon Eridani'
EPSILON_ERIDANI_TYPE = 'STAR'
EPSILON_ERIDANI_CLASSIFICATION = 'K-type Orange Dwarf' 
EPSILON_ERIDANI_DESCRIPTION = 'A young orange dwarf star located'

# ⭐ Тау Кита
TAU_CETI_CALC_ID_SYSTEM = 'tau'
TAU_CETI_CALC_SELECT = 'tau_ceti'
TAU_CETI_CLASS = 'tau'
TAU_CETI_NAME = 'TAU CETI'
TAU_CETI_NAME_MC = 'Tau Ceti'
TAU_CETI_TYPE = 'STAR'
TAU_CETI_CLASSIFICATION = 'G-type Yellow Dwarf' 
TAU_CETI_DESCRIPTION = 'A stable, metal-poor yellow dwarf remarkably similar to our Sun'

# ⭐ Звезда Тигардена
TEEGARDEN_CALC_ID_SYSTEM = 'teegarden'
TEEGARDEN_CALC_SELECT = 'teegarden-star'
TEEGARDEN_CLASS = 'teegarden'
TEEGARDEN_NAME = "TEEGARDEN'S"
TEEGARDEN_NAME_MC = "Teegarden's Star"
TEEGARDEN_TYPE = 'STAR'
TEEGARDEN_CLASSIFICATION = 'M-type Ultra-Cool Dwarf' 
TEEGARDEN_DESCRIPTION = 'An extremely faint ultra-cool red dwarf, one of the'

# ⭐ TRAPPIST-1
TRAPPIST_1_CALC_ID_SYSTEM = 'trappist'
TRAPPIST_1_CALC_SELECT = 'trappist-1'
TRAPPIST_1_CLASS = 'trappist'
TRAPPIST_1_NAME = 'TRAPPIST-1'
TRAPPIST_1_NAME_MC = 'TRAPPIST-1'
TRAPPIST_1_TYPE = 'STAR'
TRAPPIST_1_CLASSIFICATION = 'Ultra-Cool Planetary Dwarf' 
TRAPPIST_1_DESCRIPTION = 'An extraordinary ultra-cool red dwarf hosting seven Earth-sized'

# ==========================================
# 💬 ТЕКСТЫ UI (UI Texts)
# ==========================================

# Фазы онбординга
PHASE_1_IDENTITY = 'Phase 1: Operator Identity'
PHASE_2_SECURITY = 'Phase 2: Security Setup'

# Приветствия и статусы
WELCOME_OPERATOR = 'Welcome aboard, new Operator.'
PROTOCOL_VERIFIED = '✅ Access Protocol Verified'

# Основные экраны
RESTORATION_PROTOCOL = 'Access Restoration Protocol'
COLONIZATION_ACCESS = 'Access to Colonization Assessment System'

# Модалки на странице "Калькулятора полетов"
CALC_MODAL_SELECT_SYSTEMS = "Please select both Departure and Arrival systems first."
CALC_MODAL_SELECT_PLANETS = "Please select both Departure and Arrival planets."
CALC_MODAL_SELECT_VESSEL = "Please select a Vessel Class."
CALC_MODAL_INFO = "Flight Calculation Methodology"
CALC_MODAL_WARNING_EARTH_MARS = "Distance: 0.000031 light-years (minimum required: 1.0 ly)"

# Модалки и тексты на странице "Контроль миссии"
DIRECTIVE_ORBITAL = "ORBITAL"
DIRECTIVE_EXPEDITION = "EXPEDITION"
DIRECTIVE_COLONIZATION = "COLONIZATION"
VESSEL_ORBITAL = "HORIZON"
VESSEL_EXPEDITION = "POLARIS"
VESSEL_COLONIZATION = "PANGAEA"
ION_DRIVE = "ION DRIVE"
PLASMA_DRIVE = "PLASMA DRIVE"
ANTIMATTER_PULSE = "ANTIMATTER PULSE"
GENESIS_CORE = "GENESIS CORE"
CLASSIFIED = "CLASSIFIED"

# Модалки и тексты на странице "Расчета индекса КИС"
CASSANDRA_INDEX_TEXT = "CASSANDRA INDEX OF SUITABILITY"
CIS_TEXT_DEEP_SCAN_READY = "DEEP SCAN TERMINAL READY"
CIS_ERROR_RESULT_IN_ARCHIVE = "Scan result for EARTH already in archive. Please select another planet."
CIS_PLANET_MODAL_TEXT = "SELECT SCAN TARGET"
CIS_INFO_MODAL_TEXT = "CIS SCAN PARAMETERS"
CIS_INFO_MODAL_HABITABLE_ZONE = "HABITABLE ZONE"
CIS_INFO_MODAL_CLIMATE = "CLIMATE"
CIS_INFO_MODAL_STAR_RADIATION = "STAR RADIATION"
CIS_NO_SCAN_ARCHIVE = "NO SCANS IN ARCHIVE"
CIS_FORMULA_MODAL_TEXT = "CIS CALCULATION METHODOLOGY"
CIS_FORMULA_METHODOLOGY_TEXT = "METHODOLOGY: EARTH = 100%"
CIS_FORMULA_WEIGHTED_TEXT = "WEIGHTED FORMULA"
CIS_FORMULA_MAGNETIC_TEXT = "MAGNETIC SHIELD MECHANIC"
CIS_FORMULA_EXAMPLE_TEXT = "CALCULATION EXAMPLE: MARS"

# ==========================================
#  Телеметрия: Синий блок (Ожидание / Статусы)
# ==========================================
            
_BLUE_PREFIX = '> SYSTEM READY. AWAITING '

BLUE_TELEMETRY_AWAITING_OPERATOR = f"{_BLUE_PREFIX}OPERATOR REGISTRATION"
BLUE_TELEMETRY_AWAITING_SECURITY = f"{_BLUE_PREFIX}SECURITY REGISTRATION"
BLUE_TELEMETRY_AWAITING_CONNECTION = f"{_BLUE_PREFIX}CONNECTION" 
BLUE_TELEMETRY_AWAITING_RESTORATION = f"{_BLUE_PREFIX}RESTORATION PROTOCOL"

# ==========================================
# 🟢 Телеметрия: Зелёный блок (Успех / Завершение)
# ==========================================

_GREEN_BASE_PREFIX = '> '
_GREEN_WELCOME_PREFIX = f"{_GREEN_BASE_PREFIX}CONNECTION ESTABLISHED. WELCOME, "

GREEN_TELEMETRY_REGISTRATION_COMPLETE = f"{_GREEN_BASE_PREFIX}REGISTRATION COMPLETE. OPERATOR ACCOUNT ACTIVATED."
GREEN_TELEMETRY_SYSTEM_READY_AURORA = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SYSTEM READY FOR WORK. AWAITING COMMANDS."
GREEN_TELEMETRY_SELECT_STAR_SYSTEM_AURORA = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SELECT A STAR SYSTEM FOR INVESTIGATION."
GREEN_TELEMETRY_SELECT_STAR_SYSTEM_SOL_AURORA = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SCANNING SOL (SUN) SYSTEM... 6 PLANETS DETECTED. AWAITING SELECTION."

GREEN_TELEMETRY_WELCOME_AURORA = f"{_GREEN_WELCOME_PREFIX}SPECIALIST AURORA"
GREEN_TELEMETRY_WELCOME_NOVA = f"{_GREEN_WELCOME_PREFIX}ENGINEER NOVA"
GREEN_TELEMETRY_WELCOME_ORION = f"{_GREEN_WELCOME_PREFIX}COMMANDER ORION"
GREEN_TELEMETRY_WELCOME_KNOPA = f"{_GREEN_WELCOME_PREFIX}PILOT KNOPA" 

GREEN_TELEMETRY_RESTORATION_COMPLETE = f"{_GREEN_BASE_PREFIX}RESTORATION COMPLETE. NEW CREDENTIALS ISSUED." 

GREEN_TELEMETRY_STAR_INFO_SUN = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING SOL (THE SUN) DATA..."
GREEN_TELEMETRY_STAR_INFO_ALPHA_CENTAURI = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING ALPHA CENTAURI A DATA..."
GREEN_TELEMETRY_STAR_INFO_EPSILON_ERIDANI = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING EPSILON ERIDANI DATA..."
GREEN_TELEMETRY_STAR_INFO_TAU_CETI = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TAU CETI DATA..."
GREEN_TELEMETRY_STAR_INFO_TEEGARDEN = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TEEGARDEN'S DATA..."
GREEN_TELEMETRY_STAR_INFO_TRAPPIST_1 = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TRAPPIST-1 DATA..."
GREEN_TELEMETRY_STAR_INFO_SAGITTARIUS_A = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING SAGITTARIUS A* DATA..."
GREEN_TELEMETRY_PLANET_MERCURY_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, MERCURY. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_PROXIMA_B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, PROXIMA B. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TAU_CETI_E_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TAU CETI E. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_EPSILON_ERIDANI_C_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, EPSILON ERIDANI C. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TEEGARDEN_B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TEEGARDEN B. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TRAPPIST_1B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TRAPPIST-1B. DOWNLOADING PLANETARY METRICS..."

GREEN_TELEMETRY_CIS_READY_TO_BEGIN = f"{_GREEN_BASE_PREFIX}CASSANDRA: SYSTEM READY. ADD TARGET TO BEGIN."
GREEN_TELEMETRY_CIS_ARCHIVE_CLEARED = f"{_GREEN_BASE_PREFIX}CASSANDRA: ARCHIVE CLEARED. ALL STATES RESET. SYSTEM READY." 
GREEN_TELEMETRY_CIS_TARGET_TRAPPIST_1H = f"{_GREEN_BASE_PREFIX}CASSANDRA: TARGET ACQUIRED: TRAPPIST-1H. DATA LOADED. READY FOR SCAN."
GREEN_TELEMETRY_CIS_TARGET_VENUS = f"{_GREEN_BASE_PREFIX}CASSANDRA: TARGET ACQUIRED: VENUS. DATA LOADED. READY FOR SCAN."
GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TRAPPIST_1H = f"{_GREEN_BASE_PREFIX}CASSANDRA: SCAN COMPLETE: TRAPPIST-1H — CIS 43.0%"
GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TEEGARDEN_B = f"{_GREEN_BASE_PREFIX}CASSANDRA: SCAN COMPLETE: TEEGARDEN B — CIS 55.6%"
GREEN_TELEMETRY_CIS_SCAN_RECORD_DELETED_TRAPPIST_1H = f"{_GREEN_BASE_PREFIX}CASSANDRA: RECORD DELETED: TRAPPIST-1H. SCANNER RESET."

# ==========================================
# 🏷️ Заголовки и футеры
# ==========================================
LOGO_CASSAN = 'CASSAN'
LOGO_DRA = 'DRA'
GALAXY_TITLE = 'GALAXY MILKY WAY'
STAR_SYSTEM_SUN = 'STAR SYSTEM SOL'
STAR_SYSTEM_TRAPPIST_TITLE = 'STAR SYSTEM TRAPPIST-1'
PROJECT_TITLE = 'PLANETARY HABITABILITY ASSESSMENT PROJECT'
PROJECT_SLOGAN = 'We Find a New Home Among the Stars'
COPYRIGHT_TEXT = 'Evknopia © 2026'

# ==========================================
# ⚠️ ОШИБКИ ВАЛИДАЦИИ ПОЛЕЙ (Красный текст в error block)
# ==========================================

RED_ERROR_AUTH_INVALID = '⚠️ Invalid callsign or access code'

RED_ERROR_CALLSIGN_AURORA_RESERVED = "⚠️ Callsign 'AURORA' is already in use. This identity is reserved."
RED_ERROR_CALLSIGN_KNOPA_RESERVED = "⚠️ Callsign 'KNOPA' is already in use. This identity is reserved."
RED_ERROR_CALLSIGN_ORION_RESERVED = "⚠️ Callsign 'ORION' is already in use. This identity is reserved."

RED_ERROR_ROLE_MISMATCH = '⚠️ Registration suspended. Pre-allocated identity requires ENGINEER role.'
RED_ERROR_CAPACITY_REACHED = '⚠️ Registration suspended. System capacity reached. Only pending activation: NOVA.'
RED_ERROR_ALREADY_RESTORED = "⚠️ Operator 'KNOPA' has already been restored. Please use your new credentials to log in." 

RED_ERROR_SECURITY_FAILED = "️ Security protocol failed. Invalid credentials provided."
RED_ERROR_ACCESS_RECOVERY = 'Restoration unavailable. Only operator KNOPA is eligible for access recovery.'

RED_ERROR_DESTINATION_PLANET = 'Mission parameters incomplete. Please select a destination planet.'
RED_ERROR_DIRECTIVE = 'Please select a mission directive.'
RED_ERROR_DRIVE_TYPE = 'Please select a Drive Type.'
RED_ERROR_SENSOR = 'Please select a Sensor Array configuration.'
RED_ERROR_SHIELD = 'Please select a Shield System configuration.'
RED_ERROR_SYSTEM = 'Please select a Flight Control System configuration.'
RED_ERROR_TRAJECTORY = 'Trajectory calculation required. Click on the route to begin.'


# ==========================================
# 🚨 ТЕЛЕМЕТРИЯ ОШИБОК (Красный текст системных сообщений)
# ==========================================
_RED_TELEMETRY_PREFIX = '> '
_RED_SYSTEM_LOCKED_PREFIX = f"{_RED_TELEMETRY_PREFIX}SYSTEM LOCKED. "
_RED_SECURITY_FAILED_PREFIX = f"{_RED_TELEMETRY_PREFIX}SECURITY PROTOCOL FAILED. "

RED_TELEMETRY_ACCESS_DENIED = f"{_RED_TELEMETRY_PREFIX}CASSANDRA: ACCESS DENIED. REDIRECTING..."
RED_TELEMETRY_DATA_CORRUPTED = f"{_RED_TELEMETRY_PREFIX}CASSANDRA: DATA CORRUPTED. REDIRECTING..."
RED_TELEMETRY_SYSTEM_FAILURE = f"{_RED_TELEMETRY_PREFIX}SYSTEM FAILURE. INVALID CREDENTIALS"

RED_TELEMETRY_CALLSIGN_AURORA_EXISTS = f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'AURORA' ALREADY EXISTS"
RED_TELEMETRY_CALLSIGN_KNOPA_EXISTS = f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'KNOPA' ALREADY EXISTS"
RED_TELEMETRY_CALLSIGN_ORION_EXISTS = f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'ORION' ALREADY EXISTS"

RED_TELEMETRY_ROLE_MISMATCH = f"{_RED_SYSTEM_LOCKED_PREFIX}ROLE MISMATCH DETECTED"
RED_TELEMETRY_UNKNOWN_USER = f"{_RED_SYSTEM_LOCKED_PREFIX}PLEASE ENTER CORRECT FULL NAME AND CALLSIGN"

RED_TELEMETRY_RESTORATION_ABORTED = f"{_RED_SECURITY_FAILED_PREFIX}RESTORATION ABORTED"
RED_TELEMETRY_SECURITY_INVALID = f"{_RED_SYSTEM_LOCKED_PREFIX}INVALID CREDENTIALS."
RED_TELEMETRY_OPERATOR_RESTORED = f"{_RED_SECURITY_FAILED_PREFIX}OPERATOR ALREADY RESTORED."



