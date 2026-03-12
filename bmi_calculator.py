#!/usr/bin/env python3
from __future__ import annotations


def _parse_positive_number(raw: str, *, field_name: str) -> float:
    raw = raw.strip().lstrip("\ufeff").replace(",", ".")
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"{field_name}: ожидается число, получено: {raw!r}") from exc
    if value <= 0:
        raise ValueError(f"{field_name}: значение должно быть > 0, получено: {value}")
    return value


def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Недовес"
    if bmi < 25:
        return "Норма"
    if bmi < 30:
        return "Избыточный вес"
    if bmi < 35:
        return "Ожирение I степени"
    if bmi < 40:
        return "Ожирение II степени"
    return "Ожирение III степени"


def calculate_bmi(*, height_cm: float, weight_kg: float) -> float:
    height_m = height_cm / 100.0
    return weight_kg / (height_m**2)


def main() -> int:
    try:
        height_cm = _parse_positive_number(
            input("Введите рост (см): "),
            field_name="Рост (см)",
        )
        weight_kg = _parse_positive_number(
            input("Введите вес (кг): "),
            field_name="Вес (кг)",
        )
        bmi = calculate_bmi(height_cm=height_cm, weight_kg=weight_kg)
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван.")
        return 130
    except ValueError as exc:
        print(f"Ошибка: {exc}")
        return 2

    print(f"BMI: {bmi:.2f}")
    print(f"Категория: {bmi_category(bmi)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
