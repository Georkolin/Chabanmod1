import json
import os

from mymodule import (
    translate_text,
    kmh_to_ms,
    ms_to_kmh,
    compare_speeds,
    LANGUAGES,
    LANGUAGE_NAMES,
)

DATA_FILE = "MyData.json"

def read_data(filename: str):
    if not os.path.exists(filename):
        return None
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        v1   = float(data["v1"])
        v2   = float(data["v2"])
        lang = str(data["lang"]).strip().lower()
        if v1 <= 0 or v2 <= 0:
            return None
        return v1, v2, lang
    except (KeyError, ValueError, json.JSONDecodeError):
        return None

def save_data(filename: str, v1: float, v2: float, lang: str):
    data = {"v1": v1, "v2": v2, "lang": lang}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def scenario_input():
    print("Введіть швидкість v1 (км/год): ", end="")
    v1 = float(input())

    print("Введіть швидкість v2 (м/с): ", end="")
    v2 = float(input())

    print("Введіть мову інтерфейсу: ", end="")
    lang = input().strip().lower()

    save_data(DATA_FILE, v1, v2, lang)
    print(f"Дані збережено в файл [{DATA_FILE}]")

def scenario_compute(v1: float, v2: float, lang: str):
    if lang not in LANGUAGES:
        lang = "uk"

    lang_name = LANGUAGE_NAMES[lang]

    v1_ms  = kmh_to_ms(v1)  
    v2_kmh = ms_to_kmh(v2)   

    t_mova   = translate_text("Мова", lang)
    t_v1     = translate_text("Швидкість v1 (км/год)", lang)
    t_v2     = translate_text("Швидкість v2 (м/с)", lang)
    t_conv1  = translate_text(f"Швидкість {v1} км/год = {v1_ms} м/с", lang)
    t_conv2  = translate_text(f"Швидкість {v2} м/с = {v2_kmh} км/год", lang)
    t_result = translate_text(compare_speeds(v1, v2), lang)

    print(f"{t_mova}: {lang_name}")
    print(f"{t_v1}: {v1}")
    print(f"{t_v2}: {v2}")
    print()
    print(t_conv1)
    print(t_conv2)
    print()
    print(t_result)

def main():
    result = read_data(DATA_FILE)

    if result is None:
        scenario_input()     
    else:
        v1, v2, lang = result
        scenario_compute(v1, v2, lang)  

if __name__ == "__main__":
    main()