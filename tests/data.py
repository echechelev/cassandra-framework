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

# ── Аутентификация и вход ──
INDEX_URL = "index.html"
SIGNUP_URL = "signup.html"
LOGIN_URL = "login.html"
ACCESS_RESTORATION_URL = "access-restoration.html"

# ── Основные страницы навигации ──
DASHBOARD_URL = "dashboard.html"
GALAXY_MAP_URL = "galaxy-map.html"
FLIGHT_CALC_URL = "flight-calc.html"
CIS_INDEX_TABLE_URL = "cis-index-table.html"
MISSION_CONTROL_URL = "mission-control.html"
CASSANDRA_SETTINGS_URL = "settings.html"

# ═══════════════════════════════════════════════════
# ✨ ЗВЁЗДНЫЕ СИСТЕМЫ (словари URL)
# ═══════════════════════════════════════════════════

# Star System (страница системы)
STAR_SYSTEM_URL = {
    "no-star": "star-system.html",
    "sun": "star-system.html?star=sun",
    "alpha-centauri-a": "star-system.html?star=alpha-centauri-a",
    "epsilon-eridani": "star-system.html?star=epsilon-eridani",
    "tau-ceti": "star-system.html?star=tau-ceti",
    "teegarden": "star-system.html?star=teegarden",
    "trappist-1": "star-system.html?star=trappist-1",
}

# Star Info (страница информации о звезде)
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

# ═══════════════════════════════════════════════════
# 🪐 ПЛАНЕТЫ (словари URL по звёздам)
# ═══════════════════════════════════════════════════

# Солнечная система

PLANET_URL_SUN = {
    "default": "planet.html",
    "mercury": "planet.html?star=sun&planet=mercury",
    "venus": "planet.html?star=sun&planet=venus",
    "earth": "planet.html?star=sun&planet=earth",
    "mars": "planet.html?star=sun&planet=mars",
    "uranus": "planet.html?star=sun&planet=uranus",
    "neptune": "planet.html?star=sun&planet=neptune",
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

# ═══════════════════════════════════════════════════
# ⛔ НЕГАТИВНЫЕ СЦЕНАРИИ (для test_errors.py)
# ═══════════════════════════════════════════════════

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
# 📡 ПОЗЫВНЫЕ И ИМЕНА (Callsigns & Names)
# ==========================================

# Позывные (Callsigns)
CALLSIGN_KNOPA = "KNOPA"
CALLSIGN_NOVA = "NOVA"
CALLSIGN_AURORA = USERS["users"]["AURORA"]["callsign"]
CALLSIGN_ORION = USERS["users"]["ORION"]["callsign"]
CALLSIGN_MIN_VALID_4_CHARS = "ABCD"

# Отображаемые имена (Full Names)
NAME_KNOPA = "Knopa"
NAME_NOVA = "Nova"
NAME_AURORA = "Aurora"
NAME_ORION = "Orion"
NAME_IVAN = "Ivan"

# Имена в телеметрии
TELEMETRY_NAME_KNOPA = "KNOPA"
TELEMETRY_NAME_AURORA = "AURORA"
TELEMETRY_NAME_NOVA = "NOVA"
TELEMETRY_NAME_ORION = "ORION"

# ==========================================
# 🔐 АУТЕНТИФИКАЦИЯ (Authentication)
# ==========================================

# Access Codes
ACCESS_CODE_KNOPA = "AERO_99"
ACCESS_CODE_NOVA = "QUASAR_5"
ACCESS_CODE_AURORA = USERS["users"]["AURORA"]["access_code"]
ACCESS_CODE_ORION = USERS["users"]["ORION"]["access_code"]

# Recovery Ciphers
RECOVERY_CIPHER_NOVA = "COMETA"
RECOVERY_CIPHER_KNOPA = "AERO"


# ═══════════════════════════════════════════════════
# ⛔ НЕГАТИВНЫЕ ДАННЫЕ (Invalid Data for Errors)
# ═══════════════════════════════════════════════════

# Слишком короткие значения (валидация минимальной длины)
CALLSIGN_TOO_SHORT = "ABC"
FULL_NAME_TOO_SHORT = "ABC"
ACCESS_CODE_TOO_SHORT = "ABC"
RECOVERY_CIPHER_TOO_SHORT = "ABC"
MIN_VALID_LENGTH_STR = "ABCD"

# Невалидные / Неправильные значения
CALLSIGN_WRONG = "IVAN"
ACCESS_CODE_WRONG = "WRONG_CODE"
RECOVERY_CIPHER_WRONG = "WRONG"

# Инъекции
SQL_INJECTION_PAYLOAD = "' OR '1'='1'"
SQL_INJECTION_SANITIZED_CALLSIGN = "OR11"
SQL_INJECTION_SANITIZED_CIPHER = "OR"

# ==========================================
# 🎖️ РОЛИ, ФУНКЦИИ И УРОВНИ ДОСТУПА (Roles & Access)
# ==========================================

# Роли (значения для select на форме регистрации)
ROLE_COMMANDER = "COMMANDER"
ROLE_SPECIALIST = "SPECIALIST"
ROLE_ENGINEER = "ENGINEER"
ROLE_PILOT = "PILOT"

# Отображаемые роли (текст с эмодзи в сводке на Шаге 3)
ROLE_DISPLAY_COMMANDER = "🏅 Commander"
ROLE_DISPLAY_SPECIALIST = "🛰️ Specialist"
ROLE_DISPLAY_ENGINEER = "⚙️ Engineer"
ROLE_DISPLAY_PILOT = "✈️ Pilot"

# Функции операторов
FUNCTION_COMMANDER = "Command & Strategy"
FUNCTION_PILOT = "Flight Operations"
FUNCTION_SPECIALIST = "Comms & Diagnostics"
FUNCTION_ENGINEER = "Systems Engineering"

# Уровни доступа (автоматически присваиваются по роли)
ACCESS_LEVEL_COMMANDER = "1"
ACCESS_LEVEL_SPECIALIST = "2"
ACCESS_LEVEL_ENGINEER = "3"

# ID операторов
OPERATOR_ID_NOVA = "512-3A"
OPERATOR_ID_KNOPA = "769-1A"

# Роли в инфо-панелях (если отличаются от ROLE_*)
INFO_PANEL_ROLE_COMMANDER = "COMMANDER"
INFO_PANEL_ROLE_SPECIALIST = "SPECIALIST"
INFO_PANEL_ROLE_ENGINEER = "ENGINEER"
INFO_PANEL_ROLE_PILOT = "PILOT"

# ═══════════════════════════════════════════════════
# 🌌 ПЛАНЕТЫ СОЛНЕЧНОЙ СИСТЕМЫ (Solar System Planets)
# ═══════════════════════════════════════════════════

# ── 🌐 Общие статусы (General Statuses) ──
PLANET_EXPLORATION_STATUS = "BEYOND REACH — Physical landing currently"

# ── 🌑 Меркурий (Mercury) ──
MERCURY_ID = "planet-mercury-btn"
MERCURY_CALC_SELECT = "Mercury"
MERCURY_NAME = "MERCURY"
MERCURY_MASS = "0.055 M⊕"
MERCURY_PLANETARY_PROFILE = "The smallest planet in the"
MERCURY_EXPLORATION_STATUS = "NO LANDINGS — Multiple flybys"

# ── 🌟 Венера (Venus) ──
VENUS_ID = "planet-venus-btn"
VENUS_CALC_SELECT = "Venus"
VENUS_NAME = "VENUS"
VENUS_CIS_DESCRIPTION = "Planet is unsuitable for colonization."
VENUS_CIS_WARNING = "CRITICAL: Zero magnetic shielding leaves surface"

# ── 🌍 Земля (Earth) ──
EARTH_ID = "planet-earth-btn"
EARTH_CALC_SELECT = "earth"
EARTH_NAME = "EARTH"
EARTH_CSS_CLASS = "planet-icon.planet-earth"
EARTH_COLOR = "#4da6ff"

# ── 🔴 Марс (Mars) ──
MARS_ID = "planet-mars-btn"
MARS_CALC_SELECT = "mars"
MARS_NAME = "MARS"

# ── 🧊 Уран (Uranus) ──
URANUS_ID = "planet-uranus-btn"
URANUS_CALC_SELECT = "uranus"
URANUS_NAME = "URANUS"

# ── 🌊 Нептун (Neptune) ──
NEPTUNE_ID = "planet-neptune-btn"
NEPTUNE_CALC_SELECT = "neptune"
NEPTUNE_NAME = "NEPTUNE"

# ═══════════════════════════════════════════════════
# 🌠 ПЛАНЕТЫ АЛЬФЫ ЦЕНТАВРА (Alpha Centauri Planets)
# ═══════════════════════════════════════════════════

# ── 🪐 Проксима B (Proxima b) ──
PROXIMA_B_ID = "planet-proxima-b-btn"
PROXIMA_B_CALC_SELECT = "proxima-b"
PROXIMA_B_NAME = "PROXIMA B"
PROXIMA_B_NAME_MC = "Proxima b"
PROXIMA_B_MASS = "~1.2 M⊕"
PROXIMA_B_PLANETARY_PROFILE = "The closest known exoplanet"

# ── 🔵 Проксима C (Proxima c) ──
PROXIMA_C_ID = "planet-proxima-c-btn"
PROXIMA_C_CALC_SELECT = "proxima-c"
PROXIMA_C_NAME = "PROXIMA C"
PROXIMA_C_NAME_MC = "Proxima c"

# ── 🌑 Проксима D (Proxima d) ──
PROXIMA_D_ID = "planet-proxima-d-btn"
PROXIMA_D_CALC_SELECT = "proxima-d"
PROXIMA_D_NAME = "PROXIMA D"
PROXIMA_D_NAME_MC = "Proxima d"

# ═══════════════════════════════════════════════════
# 🟠 ПЛАНЕТЫ ЭПСИЛОН ЭРИДАНА (Epsilon Eridani Planets)
# ═══════════════════════════════════════════════════

# ── 🪐 Эпсилон Эридана C (Epsilon Eridani c) ──
EPSILON_ERIDANI_C_ID = "planet-epsilon-eridani-c-btn"
EPSILON_ERIDANI_C_CALC_SELECT = "epsilon-eridani-c"
EPSILON_ERIDANI_C_NAME = "EPSILON ERIDANI C"
EPSILON_ERIDANI_C_NAME_MC = "Epsilon Eridani c"
EPSILON_ERIDANI_C_MASS = "~248 M⊕"
EPSILON_ERIDANI_C_PLANETARY_PROFILE = "A massive gas giant orbiting Epsilon Eridani"

# ═══════════════════════════════════════════════════
# 🌟 ПЛАНЕТЫ ТАУ КИТА (Tau Ceti Planets)
# ═══════════════════════════════════════════════════

# ── 🌍 Тау Кита e (Tau Ceti e) ──
TAU_CETI_E_ID = "planet-tau-ceti-e-btn"
TAU_CETI_E_CALC_SELECT = "tau-ceti-e"
TAU_CETI_E_NAME = "TAU CETI E"
TAU_CETI_E_NAME_MC = "Tau Ceti e"
TAU_CETI_E_MASS = "~4.29 M⊕"
TAU_CETI_E_PLANETARY_PROFILE = "A super-Earth located in the habitable zone"

# ── 🌊 Тау Кита f (Tau Ceti f) ──
TAU_CETI_F_ID = "planet-tau-ceti-f-btn"
TAU_CETI_F_CALC_SELECT = "tau-ceti-f"
TAU_CETI_F_NAME = "TAU CETI F"
TAU_CETI_F_NAME_MC = "Tau Ceti f"

# ── 🧊 Тау Кита g (Tau Ceti g) ──
TAU_CETI_G_ID = "planet-tau-ceti-g-btn"
TAU_CETI_G_CALC_SELECT = "tau-ceti-g"
TAU_CETI_G_NAME = "TAU CETI G"
TAU_CETI_G_NAME_MC = "Tau Ceti g"

# ── ❄️ Тау Кита h (Tau Ceti h) ──
TAU_CETI_H_ID = "planet-tau-ceti-h-btn"
TAU_CETI_H_CALC_SELECT = "tau-ceti-h"
TAU_CETI_H_NAME = "TAU CETI H"
TAU_CETI_H_NAME_MC = "Tau Ceti h"

# ═══════════════════════════════════════════════════
# 🔴 ПЛАНЕТЫ ТИГАРДЕНА (Teegarden Planets)
# ═══════════════════════════════════════════════════

# ── 🌑 Тигарден b (Teegarden b) ──
TEEGARDEN_B_ID = "planet-teegarden-b-btn"
TEEGARDEN_B_CALC_SELECT = "teegarden-b"
TEEGARDEN_B_NAME = "TEEGARDEN B"
TEEGARDEN_B_NAME_MC = "Teegarden b"
TEEGARDEN_B_MASS = "~1.05 M⊕"
TEEGARDEN_B_PLANETARY_PROFILE = "One of the most Earth-like exoplanets"

# ── 🌒 Тигарден c (Teegarden c) ──
TEEGARDEN_C_ID = "planet-teegarden-c-btn"
TEEGARDEN_C_CALC_SELECT = "teegarden-c"
TEEGARDEN_C_NAME = "TEEGARDEN C"
TEEGARDEN_C_NAME_MC = "Teegarden c"

# ═══════════════════════════════════════════════════
# 🌌 ПЛАНЕТЫ TRAPPIST-1 (TRAPPIST-1 Planets)
# ═══════════════════════════════════════════════════

# ── 🔴 TRAPPIST-1 b ──
TRAPPIST_1B_ID = "planet-trappist-1b-btn"
TRAPPIST_1B_CALC_SELECT = "trappist-1b"
TRAPPIST_1B_NAME = "TRAPPIST-1B"
TRAPPIST_1B_NAME_MC = "TRAPPIST-1 b"
TRAPPIST_1B_MASS = "~1.02 M⊕"
TRAPPIST_1B_PLANETARY_PROFILE = "The innermost known planet"

# ── 🟠 TRAPPIST-1 c ──
TRAPPIST_1C_ID = "planet-trappist-1c-btn"
TRAPPIST_1C_CALC_SELECT = "trappist-1c"
TRAPPIST_1C_NAME = "TRAPPIST-1C"
TRAPPIST_1C_NAME_MC = "TRAPPIST-1c"

# ── 🟡 TRAPPIST-1 d ──
TRAPPIST_1D_ID = "planet-trappist-1d-btn"
TRAPPIST_1D_CALC_SELECT = "trappist-1d"
TRAPPIST_1D_NAME = "TRAPPIST-1D"
TRAPPIST_1D_NAME_MC = "TRAPPIST-1d"

# ── 🌍 TRAPPIST-1 e ──
TRAPPIST_1E_ID = "planet-trappist-1e-btn"
TRAPPIST_1E_CALC_SELECT = "trappist-1e"
TRAPPIST_1E_NAME = "TRAPPIST-1E"
TRAPPIST_1E_NAME_MC = "TRAPPIST-1e"

# ── 🔵 TRAPPIST-1 f ──
TRAPPIST_1F_ID = "planet-trappist-1f-btn"
TRAPPIST_1F_CALC_SELECT = "trappist-1f"
TRAPPIST_1F_NAME = "TRAPPIST-1F"
TRAPPIST_1F_NAME_MC = "TRAPPIST-1f"

# ── 🧊 TRAPPIST-1 g ──
TRAPPIST_1G_ID = "planet-trappist-1g-btn"
TRAPPIST_1G_CALC_SELECT = "trappist-1g"
TRAPPIST_1G_NAME = "TRAPPIST-1G"
TRAPPIST_1G_NAME_MC = "TRAPPIST-1g"

# ── ⚪ TRAPPIST-1 h ──
TRAPPIST_1H_ID = "planet-trappist-1h-btn"
TRAPPIST_1H_CALC_SELECT = "trappist-1h"
TRAPPIST_1H_NAME = "TRAPPIST-1H"
TRAPPIST_1H_NAME_MC = "TRAPPIST-1h"

# ═══════════════════════════════════════════════════
# 🌟 ДАННЫЕ ЗВЁЗД И ОБЪЕКТОВ (CSS Classes & Text & Classification)
# ═══════════════════════════════════════════════════

# ── 🕳️ Чёрная дыра (Стрелец A*) ──
SAGITTARIUS_A_CLASS = "black-hole"
SAGITTARIUS_A_NAME = "SAGITTARIUS A*"
SAGITTARIUS_A_TYPE = "BLACK HOLE"
SAGITTARIUS_A_CLASSIFICATION = "Supermassive Black Hole (SMBH)"
SAGITTARIUS_A_DESCRIPTION = "This supermassive object acts as the gravitational anchor"

# ── ☀️ Солнце (Sol) ──
SOL_CALC_ID_SYSTEM = "sol"
SUN_CALC_SELECT = "sun"
SUN_CLASS = "sun"
SUN_NAME = "SOL (THE SUN)"
SUN_TYPE = "STAR"
SUN_CLASSIFICATION = "G-type Yellow Dwarf"
SUN_DESCRIPTION = "The central star of our planetary system"

# ── ⭐ Альфа Центавра A (Alpha Centauri A) ──
ALPHA_CENTAURI_CALC_ID_SYSTEM = "alpha"
ALPHA_CENTAURI_CALC_SELECT = "alpha-centauri-a"
ALPHA_CENTAURI_CLASS = "alpha"
ALPHA_CENTAURI_NAME = "ALPHA CENTAURI A"
ALPHA_CENTAURI_NAME_MC = "Alpha Centauri A"
ALPHA_CENTAURI_TYPE = "STAR SYSTEM"
ALPHA_CENTAURI_CLASSIFICATION = "Triple Star System"
ALPHA_CENTAURI_DESCRIPTION = "The closest star system to our Solar System"

# ── 🟠 Эпсилон Эридана (Epsilon Eridani) ──
EPSILON_ERIDANI_CALC_ID_SYSTEM = "epsilon"
EPSILON_ERIDANI_CALC_SELECT = "epsilon-eridani"
EPSILON_ERIDANI_CLASS = "epsilon"
EPSILON_ERIDANI_NAME = "EPSILON ERIDANI"
EPSILON_ERIDANI_NAME_MC = "Epsilon Eridani"
EPSILON_ERIDANI_TYPE = "STAR"
EPSILON_ERIDANI_CLASSIFICATION = "K-type Orange Dwarf"
EPSILON_ERIDANI_DESCRIPTION = "A young orange dwarf star located"

# ── 🟡 Тау Кита (Tau Ceti) ──
TAU_CETI_CALC_ID_SYSTEM = "tau"
TAU_CETI_CALC_SELECT = "tau_ceti"
TAU_CETI_CLASS = "tau"
TAU_CETI_NAME = "TAU CETI"
TAU_CETI_NAME_MC = "Tau Ceti"
TAU_CETI_TYPE = "STAR"
TAU_CETI_CLASSIFICATION = "G-type Yellow Dwarf"
TAU_CETI_DESCRIPTION = "A stable, metal-poor yellow dwarf remarkably similar to our Sun"

# ── 🔴 Звезда Тигардена (Teegarden's Star) ──
TEEGARDEN_CALC_ID_SYSTEM = "teegarden"
TEEGARDEN_CALC_SELECT = "teegarden-star"
TEEGARDEN_CLASS = "teegarden"
TEEGARDEN_NAME = "TEEGARDEN'S"
TEEGARDEN_NAME_MC = "Teegarden's Star"
TEEGARDEN_TYPE = "STAR"
TEEGARDEN_CLASSIFICATION = "M-type Ultra-Cool Dwarf"
TEEGARDEN_DESCRIPTION = "An extremely faint ultra-cool red dwarf, one of the"

# ── 🔴 TRAPPIST-1 ──
TRAPPIST_1_CALC_ID_SYSTEM = "trappist"
TRAPPIST_1_CALC_SELECT = "trappist-1"
TRAPPIST_1_CLASS = "trappist"
TRAPPIST_1_NAME = "TRAPPIST-1"
TRAPPIST_1_NAME_MC = "TRAPPIST-1"
TRAPPIST_1_TYPE = "STAR"
TRAPPIST_1_CLASSIFICATION = "Ultra-Cool Planetary Dwarf"
TRAPPIST_1_DESCRIPTION = (
    "An extraordinary ultra-cool red dwarf hosting seven Earth-sized"
)

# ═══════════════════════════════════════════════════
# 💬 ТЕКСТЫ UI (UI Texts)
# ═══════════════════════════════════════════════════

# ── 🎬 Фазы онбординга (Onboarding Phases) ──
PHASE_1_IDENTITY = "Phase 1: Operator Identity"
PHASE_2_SECURITY = "Phase 2: Security Setup"

# ── 👋 Приветствия и статусы (Greetings & Statuses) ──
WELCOME_OPERATOR = "Welcome aboard, new Operator."
PROTOCOL_VERIFIED = "✅ Access Protocol Verified"

# ── 🛡️ Экраны доступа (Access Screens) ──
RESTORATION_PROTOCOL = "Access Restoration Protocol"
COLONIZATION_ACCESS = "Access to Colonization Assessment System"

# ── 🚧 Заглушки и ошибки (Placeholders & Errors) ──
TITLE_SETTINGS_ERROR = "MODULE UNDER CONSTRUCTION"
TEXT_SETTINGS = "This page is currently in development."
TITLE_SETTINGS = "Cassandra Settings"

ERROR_404 = "404"

# ═══════════════════════════════════════════════════
# 🧮 КАЛЬКУЛЯТОР ПОЛЕТОВ (Flight Calculator Modals)
# ═══════════════════════════════════════════════════
CALC_MODAL_SELECT_SYSTEMS = "Please select both Departure and Arrival systems first."
CALC_MODAL_SELECT_PLANETS = "Please select both Departure and Arrival planets."
CALC_MODAL_SELECT_VESSEL = "Please select a Vessel Class."
CALC_MODAL_INFO = "Flight Calculation Methodology"
CALC_MODAL_WARNING_EARTH_MARS = (
    "Distance: 0.000031 light-years (minimum required: 1.0 ly)"
)

# ═══════════════════════════════════════════════════
# 🌍 ИНДЕКС КИС (CIS — Colonization Index System)
# ═══════════════════════════════════════════════════

# ── Общие тексты CIS ──
CIS_INDEX_TEXT = "CASSANDRA INDEX OF SUITABILITY"
CIS_TEXT_DEEP_SCAN_READY = "DEEP SCAN TERMINAL READY"
CIS_ERROR_RESULT_IN_ARCHIVE = (
    "Scan result for EARTH already in archive. Please select another planet."
)
CIS_NO_SCAN_ARCHIVE = "NO SCANS IN ARCHIVE"

# ── Модалки CIS ──
CIS_PLANET_MODAL_TEXT = "SELECT SCAN TARGET"
CIS_INFO_MODAL_TEXT = "CIS SCAN PARAMETERS"

# ── Параметры в модалке CIS INFO ──
CIS_INFO_MODAL_HABITABLE_ZONE = "HABITABLE ZONE"
CIS_INFO_MODAL_CLIMATE = "CLIMATE"
CIS_INFO_MODAL_STAR_RADIATION = "STAR RADIATION"

# ── Формула CIS ──
CIS_FORMULA_MODAL_TEXT = "CIS CALCULATION METHODOLOGY"
CIS_FORMULA_METHODOLOGY_TEXT = "METHODOLOGY: EARTH = 100%"
CIS_FORMULA_WEIGHTED_TEXT = "WEIGHTED FORMULA"
CIS_FORMULA_MAGNETIC_TEXT = "MAGNETIC SHIELD MECHANIC"
CIS_FORMULA_EXAMPLE_TEXT = "CALCULATION EXAMPLE: MARS"


# ═══════════════════════════════════════════════════
# 🎯 КОНТРОЛЬ МИССИИ (Mission Control)
# ═══════════════════════════════════════════════════

# ── Общие тексты ──
WELCOME_TEXT = (
    "Welcome to Mission Control.\n"
    'To begin planning your mission, press the "Plan Mission" button.'
)
CLASSIFIED = "CLASSIFIED"
TAP_HINT = "TAP TO BEGIN"
CARD_STATUS = "TARGET ACQUIRED"

# ── Ключи sessionStorage ──
DESTINATION_CARD_KEY = "DestinationCard1"
DIRECTIVE_CARD_KEY = "DirectiveCard2"
VESSEL_CARD_KEY = "VesselCard3"
CONFIGURATION_CARD_KEY = "ConfigurationCard4"
TRAJECTORY_CARD_KEY = "TrajectoryCard5"

# ── Карта 1: MISSION DESTINATION ──
CARD_1_MODAL_TITLE = "SELECT MISSION DESTINATION"
CARD_1_TITLE = "MISSION DESTINATION"
CARD_1_WARNING_TEXT = "Attention: The flight time shown"

# ── Карта 2: MISSION DIRECTIVE ──
CARD_2_MODAL_TITLE = "SELECT MISSION DIRECTIVE"
CARD_2_TITLE = "MISSION DIRECTIVE"
CARD_2_INFO_TEXT = "Please select Mission Directive"

DIRECTIVE_ORBITAL = "ORBITAL"
DIRECTIVE_EXPEDITION = "EXPEDITION"
DIRECTIVE_COLONIZATION = "COLONIZATION"

INFO_TEXT_EXPEDITION = (
    "👨‍🚀 CREWED EXPEDITION: Crewed landing mission with full surface exploration"
)

# ── Карта 3: VESSEL & ENGINE ──
CARD_3_TITLE = "MISSION VESSEL"
CARD_3_MODAL_TITLE = "MISSION VESSEL"

# Типы кораблей
VESSEL_HORIZON = "HORIZON"
VESSEL_POLARIS = "POLARIS"
VESSEL_PANGAEA = "PANGAEA"

# Двигатели
DRIVE_ION = "ION DRIVE"
DRIVE_PLASMA = "PLASMA DRIVE"
DRIVE_ANTIMATTER = "ANTIMATTER PULSE"
DRIVE_GENESIS = "GENESIS CORE"

# Тексты и скорости двигателей
ENGINE_INFO_PLACEHOLDER = "Please select Drive Type"
ENGINE_INFO_PLASMA = "Advanced plasma thruster generating"
SPEED_PLASMA = 0.6

# ── Карта 4: MISSION CONFIGURATION ──
CARD_4_TITLE = "MISSION CONFIGURATION"

# Заголовки модалок
TITLE_SENSOR = "SENSOR ARRAY"
TITLE_SHIELD = "SHIELD SYSTEMS"
TITLE_FLIGHT = "FLIGHT CONTROL SYSTEM"

# ── Карта 5: MISSION TRAJECTORY ──

# Заголовки модалок
CARD_5_TITLE = "MISSION TRAJECTORY"
CARD_5_MODAL_TITLE = "MISSION TRAJECTORY"
CLICK_TITLE = "CLICK TO CALCULATE"

# ── ОРБЫ КОНФИГУРАЦИИ ──

# Шаг 1: Sensors
ORB_SENSORS_BASIC = "sensors_basic"
ORB_SENSORS_STANDARD = "sensors_standard"
ORB_SENSORS_DEEP = "sensors_deep"

# Шаг 2: Shields
ORB_SHIELDS_MINIMAL = "shields_minimal"
ORB_SHIELDS_MEDIUM = "shields_medium"
ORB_SHIELDS_FULL = "shields_full"

# Шаг 3: Control
ORB_CONTROL_PROGRAMMED = "control_programmed"
ORB_CONTROL_ADAPTIVE = "control_adaptive"
ORB_CONTROL_AI = "control_ai"

# ── ДАННЫЕ ДЛЯ ТЕСТОВ РЕДАКТИРОВАНИЯ ──

# 📦 Ожидаемые данные для проверки в sessionStorage
EDIT_CARD_1 = {
    "planet": "Tau Ceti f",
    "star": "Tau Ceti",
    "cis": "78.8%",
    "cisValue": 78.8,
    "distance": "11.9 ly",
    "speed": "0.5c",
    "flightTime": "27 years 5 months and 23 days",
    "img": "assets/tau-ceti/tau-ceti-f-max.jpg",
    "scanned": False,
}

EDIT_CARD_2 = {"directive": "expedition"}

EDIT_CARD_3 = {
    "shipType": "ORBITAL",
    "shipName": "HORIZON",
    "driveName": "PLASMA DRIVE",
    "speed": 0.7,
}

EDIT_CARD_4 = {
    "sensors": {
        "option": "comms-partial",
        "name": "STANDARD ARRAY",
        "timeMod": -4,
        "successMod": 7,
    },
    "shields": {
        "option": "shields-medium",
        "name": "MEDIUM SHIELDS",
        "timeMod": -5,
        "successMod": 7,
    },
    "control": {
        "option": "cmd-hybrid",
        "name": "ADAPTIVE AI",
        "timeMod": -6,
        "successMod": 6,
    },
    "finalSpeed": "0.42c",
    "finalSuccess": 70,
}

EDIT_CARD_5 = {
    "status": "locked",
    "planet": "TRAPPIST-1h",
    "speed": 0.5,
    "flightTime": "91y 9m 28d",
    "success": 40,
}

# ── 🚀 ФИНАЛЬНЫЙ ЭКРАН ЗАПУСКА ──
LAUNCHED_SCREEN_TITLE = "MISSION LAUNCHED"

# ── МОДАЛЬНОЕ ОКНО СБРОСА КАРТОЧЕК ──

MODULE_2 = "Module 2 (Mission Directive)"
MODULE_3 = "(Mission Vessel)"
MODULE_4 = "(Mission Configuration)"
MODULE_5 = "(Mission Trajectory)"

# ═══════════════════════════════════════════════════
# 📡 ТЕЛЕМЕТРИЯ: СИНИЙ БЛОК (Ожидание / Статусы)
# ═══════════════════════════════════════════════════

_BLUE_PREFIX = "> SYSTEM READY. AWAITING "

BLUE_TELEMETRY_AWAITING_OPERATOR = f"{_BLUE_PREFIX}OPERATOR REGISTRATION"
BLUE_TELEMETRY_AWAITING_SECURITY = f"{_BLUE_PREFIX}SECURITY REGISTRATION"
BLUE_TELEMETRY_AWAITING_CONNECTION = f"{_BLUE_PREFIX}CONNECTION"
BLUE_TELEMETRY_AWAITING_RESTORATION = f"{_BLUE_PREFIX}RESTORATION PROTOCOL"

# ═══════════════════════════════════════════════════
# 🟢 ТЕЛЕМЕТРИЯ: ЗЕЛЁНЫЙ БЛОК (Успех / Завершение)
# ═══════════════════════════════════════════════════

_GREEN_BASE_PREFIX = "> "
_GREEN_WELCOME_PREFIX = f"{_GREEN_BASE_PREFIX}CONNECTION ESTABLISHED. WELCOME, "

# ── 📝 Регистрация и Приветствие (Registration & Welcome) ──
GREEN_TELEMETRY_REGISTRATION_COMPLETE = (
    f"{_GREEN_BASE_PREFIX}REGISTRATION COMPLETE. OPERATOR ACCOUNT ACTIVATED."
)
GREEN_TELEMETRY_RESTORATION_COMPLETE = (
    f"{_GREEN_BASE_PREFIX}RESTORATION COMPLETE. NEW CREDENTIALS ISSUED."
)

GREEN_TELEMETRY_WELCOME_AURORA = f"{_GREEN_WELCOME_PREFIX}SPECIALIST AURORA"
GREEN_TELEMETRY_WELCOME_NOVA = f"{_GREEN_WELCOME_PREFIX}ENGINEER NOVA"
GREEN_TELEMETRY_WELCOME_ORION = f"{_GREEN_WELCOME_PREFIX}COMMANDER ORION"
GREEN_TELEMETRY_WELCOME_KNOPA = f"{_GREEN_WELCOME_PREFIX}PILOT KNOPA"

# ── 🔭 Анализ звёздных систем (Star System Analysis) ──
GREEN_TELEMETRY_SELECT_STAR_SYSTEM_AURORA = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SELECT A STAR SYSTEM FOR INVESTIGATION."
)
GREEN_TELEMETRY_SELECT_STAR_SYSTEM_SOL_AURORA = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SCANNING SOL (SUN) SYSTEM... 6 PLANETS DETECTED. AWAITING SELECTION."

GREEN_TELEMETRY_STAR_INFO_SUN = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING SOL (THE SUN) DATA..."
)
GREEN_TELEMETRY_STAR_INFO_ALPHA_CENTAURI = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING ALPHA CENTAURI A DATA..."
)
GREEN_TELEMETRY_STAR_INFO_EPSILON_ERIDANI = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING EPSILON ERIDANI DATA..."
)
GREEN_TELEMETRY_STAR_INFO_TAU_CETI = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TAU CETI DATA..."
)
GREEN_TELEMETRY_STAR_INFO_TEEGARDEN = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TEEGARDEN'S DATA..."
)
GREEN_TELEMETRY_STAR_INFO_TRAPPIST_1 = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING TRAPPIST-1 DATA..."
)
GREEN_TELEMETRY_STAR_INFO_SAGITTARIUS_A = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ANALYZING SAGITTARIUS A* DATA..."
)

# ── 🪐 Загрузка метрик планет (Planet Metrics Download) ──
GREEN_TELEMETRY_PLANET_MERCURY_METRICS = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, MERCURY. DOWNLOADING PLANETARY METRICS..."
)
GREEN_TELEMETRY_PLANET_PROXIMA_B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, PROXIMA B. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TAU_CETI_E_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TAU CETI E. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_EPSILON_ERIDANI_C_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, EPSILON ERIDANI C. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TEEGARDEN_B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TEEGARDEN B. DOWNLOADING PLANETARY METRICS..."
GREEN_TELEMETRY_PLANET_TRAPPIST_1B_METRICS = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, TRAPPIST-1B. DOWNLOADING PLANETARY METRICS..."

# ── 🌍 Индекс КИС (CIS Operations) ──
GREEN_TELEMETRY_CIS_READY_TO_BEGIN = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: SYSTEM READY. ADD TARGET TO BEGIN."
)
GREEN_TELEMETRY_CIS_ARCHIVE_CLEARED = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: ARCHIVE CLEARED. ALL STATES RESET. SYSTEM READY."
)

GREEN_TELEMETRY_CIS_TARGET_TRAPPIST_1H = f"{_GREEN_BASE_PREFIX}CASSANDRA: TARGET ACQUIRED: TRAPPIST-1H. DATA LOADED. READY FOR SCAN."
GREEN_TELEMETRY_CIS_TARGET_VENUS = f"{_GREEN_BASE_PREFIX}CASSANDRA: TARGET ACQUIRED: VENUS. DATA LOADED. READY FOR SCAN."

GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TRAPPIST_1H = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: SCAN COMPLETE: TRAPPIST-1H — CIS 43.0%"
)
GREEN_TELEMETRY_CIS_SCAN_COMPLETE_TEEGARDEN_B = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: SCAN COMPLETE: TEEGARDEN B — CIS 55.6%"
)

GREEN_TELEMETRY_CIS_SCAN_RECORD_DELETED_TRAPPIST_1H = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: RECORD DELETED: TRAPPIST-1H. SCANNER RESET."
)

# ── 📡 Телеметрия контроля миссий (Mission Control Telemetry)
GREEN_TELEMETRY_SYSTEMS_NOMINAL = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SYSTEMS NOMINAL. STANDING BY"
)
GREEN_TELEMETRY_MISSION_DESTINATION = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, FILL IN MISSION DESTINATION"
)
GREEN_TELEMETRY_MISSION_DIRECTIVE = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, CHOOSE YOUR MISSION DIRECTIVE"
)
GREEN_TELEMETRY_MISSION_VESSEL = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, CHOOSE YOUR MISSION VESSEL"
)
GREEN_TELEMETRY_MISSION_CONFIGURATION = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, CHOOSE YOUR MISSION CONFIGURATION"
)
GREEN_TELEMETRY_TRAJECTORY_CALCULATION = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, PROCEED TO TRAJECTORY CALCULATION"
)
GREEN_TELEMETRY_PRESS_TO_LAUNCH = f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, ALL SYSTEMS READY. PRESS CASSANDRA TO LAUNCH"

# ── ⏸️ Общие статусы и Ожидание (General Statuses) ──
GREEN_TELEMETRY_SYSTEM_READY_FOR_WORK = (
    f"{_GREEN_BASE_PREFIX}CASSANDRA: AURORA, SYSTEM READY FOR WORK. AWAITING COMMANDS."
)


# ═══════════════════════════════════════════════════
# 🏷️ ЗАГОЛОВКИ И ФУТЕРЫ (Headers & Footers)
# ═══════════════════════════════════════════════════

# ── 🌌 Логотип (Logo) ──
LOGO_CASSAN = "CASSAN"
LOGO_DRA = "DRA"

# ── 🌠 Заголовки систем (System Titles) ──
GALAXY_TITLE = "GALAXY MILKY WAY"
STAR_SYSTEM_SUN = "STAR SYSTEM SOL"
STAR_SYSTEM_TRAPPIST_TITLE = "STAR SYSTEM TRAPPIST-1"

# ── 📜 Информация о проекте и Футер (Project Info & Footer) ──
PROJECT_TITLE = "PLANETARY HABITABILITY ASSESSMENT PROJECT"
PROJECT_SLOGAN = "We Find a New Home Among the Stars"
COPYRIGHT_TEXT = "Evknopia © 2026"

# ═══════════════════════════════════════════════════
# ⚠️ ОШИБКИ ВАЛИДАЦИИ (Validation Errors)
# ═══════════════════════════════════════════════════

# ── 🔐 Аутентификация и Регистрация (Auth & Registration) ──
RED_ERROR_AUTH_INVALID = "⚠️ Invalid callsign or access code"

RED_ERROR_CALLSIGN_AURORA_RESERVED = (
    "⚠️ Callsign 'AURORA' is already in use. This identity is reserved."
)
RED_ERROR_CALLSIGN_KNOPA_RESERVED = (
    "⚠️ Callsign 'KNOPA' is already in use. This identity is reserved."
)
RED_ERROR_CALLSIGN_ORION_RESERVED = (
    "⚠️ Callsign 'ORION' is already in use. This identity is reserved."
)

RED_ERROR_ROLE_MISMATCH = (
    "⚠️ Registration suspended. Pre-allocated identity requires ENGINEER role."
)
RED_ERROR_CAPACITY_REACHED = (
    "⚠️ Registration suspended. System capacity reached. Only pending activation: NOVA."
)

# ── 🛡️ Безопасность и Восстановление (Security & Recovery) ──
RED_ERROR_SECURITY_FAILED = "⚠️ Security protocol failed. Invalid credentials provided."
RED_ERROR_ALREADY_RESTORED = "⚠️ Operator 'KNOPA' has already been restored. Please use your new credentials to log in."
RED_ERROR_ACCESS_RECOVERY = (
    "⚠️ Restoration unavailable. Only operator KNOPA is eligible for access recovery."
)

# ── 🎯 Валидация форм Контроля Миссии (Mission Control Forms) ──
RED_ERROR_DESTINATION_PLANET = (
    "Mission parameters incomplete. Please select a destination planet."
)
RED_ERROR_DIRECTIVE = "Please select a mission directive."
RED_ERROR_DRIVE_TYPE = "Please select a Drive Type."
RED_ERROR_SENSOR = "Please select a Sensor Array configuration."
RED_ERROR_SHIELD = "Please select a Shield System configuration."
RED_ERROR_SYSTEM = "Please select a Flight Control System configuration."
RED_ERROR_TRAJECTORY = "Trajectory calculation required. Click on the route to begin."

# ═══════════════════════════════════════════════════
# 🚨 ТЕЛЕМЕТРИЯ ОШИБОК (Red Telemetry / System Errors)
# ═══════════════════════════════════════════════════

# ── 🏗️ Префиксы (Prefixes) ──
_RED_TELEMETRY_PREFIX = "> "
_RED_SYSTEM_LOCKED_PREFIX = f"{_RED_TELEMETRY_PREFIX}SYSTEM LOCKED. "
_RED_SECURITY_FAILED_PREFIX = f"{_RED_TELEMETRY_PREFIX}SECURITY PROTOCOL FAILED. "

# ── ⚙️ Общие системные ошибки (General System Errors) ──
RED_TELEMETRY_ACCESS_DENIED = (
    f"{_RED_TELEMETRY_PREFIX}CASSANDRA: ACCESS DENIED. REDIRECTING..."
)
RED_TELEMETRY_DATA_CORRUPTED = (
    f"{_RED_TELEMETRY_PREFIX}CASSANDRA: DATA CORRUPTED. REDIRECTING..."
)
RED_TELEMETRY_SYSTEM_FAILURE = (
    f"{_RED_TELEMETRY_PREFIX}SYSTEM FAILURE. INVALID CREDENTIALS"
)
RED_TELEMETRY_MODULE_NOT_FOUND = (
    f"{_RED_TELEMETRY_PREFIX}CASSANDRA: SETTINGS MODULE NOT FOUND "
)

# ── 🆔 Ошибки идентификации и регистрации (Identity & Registration Errors) ──
RED_TELEMETRY_CALLSIGN_AURORA_EXISTS = (
    f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'AURORA' ALREADY EXISTS"
)
RED_TELEMETRY_CALLSIGN_KNOPA_EXISTS = (
    f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'KNOPA' ALREADY EXISTS"
)
RED_TELEMETRY_CALLSIGN_ORION_EXISTS = (
    f"{_RED_SYSTEM_LOCKED_PREFIX}CALLSIGN 'ORION' ALREADY EXISTS"
)

RED_TELEMETRY_ROLE_MISMATCH = f"{_RED_SYSTEM_LOCKED_PREFIX}ROLE MISMATCH DETECTED"
RED_TELEMETRY_UNKNOWN_USER = (
    f"{_RED_SYSTEM_LOCKED_PREFIX}PLEASE ENTER CORRECT FULL NAME AND CALLSIGN"
)

# ── 🛡️ Ошибки безопасности и восстановления (Security & Recovery Errors) ──
RED_TELEMETRY_RESTORATION_ABORTED = f"{_RED_SECURITY_FAILED_PREFIX}RESTORATION ABORTED"
RED_TELEMETRY_SECURITY_INVALID = f"{_RED_SYSTEM_LOCKED_PREFIX}INVALID CREDENTIALS."
RED_TELEMETRY_OPERATOR_RESTORED = (
    f"{_RED_SECURITY_FAILED_PREFIX}OPERATOR ALREADY RESTORED."
)
