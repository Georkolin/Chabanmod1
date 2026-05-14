from deep_translator import GoogleTranslator

LANGUAGES = {
    "uk": "uk",
    "en": "en",
    "pl": "pl",
    "de": "de",
}

LANGUAGE_NAMES = {
    "uk": "Українська",
    "en": "English",
    "pl": "Polski",
    "de": "Deutsch",
}

def translate_text(text: str, lang: str) -> str:
    if lang == "uk" or lang not in LANGUAGES:
        return text
    try:
        return GoogleTranslator(source="uk", target=lang).translate(text)
    except Exception:
        return text

def kmh_to_ms(kmh: float) -> float:
    return round(kmh / 3.6, 1)

def ms_to_kmh(ms: float) -> float:
    return round(ms * 3.6, 1)

def compare_speeds(v1_kmh: float, v2_ms: float) -> str:
    v1_in_ms = kmh_to_ms(v1_kmh)

    if v1_in_ms < v2_ms:
        result = f"Швидкість v1={v1_kmh} км/год менша ніж швидкість v2={v2_ms}м/с"
    elif v1_in_ms > v2_ms:
        result = f"Швидкість v1={v1_kmh} км/год більша ніж швидкість v2={v2_ms}м/с"
    else:
        result = f"Швидкість v1={v1_kmh} км/год рівна швидкості v2={v2_ms}м/с"

    return result