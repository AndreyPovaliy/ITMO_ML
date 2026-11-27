#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Файл: demo.py - Демонстрация работы системы бронирования
Показывает примеры успешных и ошибочных операций
"""

from common import available_rooms, bookings
from booking_system import add_room, create_booking


def reset_state():
    """Сбросить состояние к исходному"""
    # Восстанавливаем изначальные данные
    global available_rooms, bookings
    
    # Оригинальный список комнат
    available_rooms = {
        101: {'id': 101, 'floor': 2, 'capacity': 2},
        102: {'id': 102, 'floor': 2, 'capacity': 4},
        103: {'id': 103, 'floor': 3, 'capacity': 2},
        104: {'id': 104, 'floor': 3, 'capacity': 6}
    }
    
    # Очищаем бронирования
    bookings = []


def main():
    """Основная демонстрация"""
    print("=" * 70)
    print("🏨 ДЕМО-РЕЖИМ: Система бронирования номеров")
    print("=" * 70)
    print()
    
    # Пример 1: Успешное добавление комнаты
    reset_state()
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 1: Добавление новой комнаты (add_room)")
    print("╚" + "═" * 68 + "╝")
    print()
    
    # Попытка добавить комнату с уже занятым номером (должна отказать)
    result = add_room(105, 4, 2)
    print(f"Результат добавления комнаты 105: {result}")
    print()
    
    # Успешное добавление новой комнаты
    reset_state()
    result = add_room(201, 1, 3)
    print(f"Результат добавления комнаты 201: {result}")
    print()
    
    # Пример 2: Успешное бронирование
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 2: УСПЕШНОЕ бронирование (create_booking)")
    print("╚" + "═" * 68 + "╝")
    print()
    
    checks = create_booking(201, "Иванов Иван Иванович", "15 03 2024", "20 03 2024")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 3: Ошибка — попытка забронировать занятый номер
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 3: ОШИБКА — повторное бронирование одного номера")
    print("╚" + "═" * 68 + "╝")
    print()
    
    # Пробуем забронировать тот же номер на другие даты
    checks = create_booking(201, "Петров Петр Петрович", "25 03 2024", "30 03 2024")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 4: Ошибка — дата заезда после выезда
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 4: ОШИБКА — дата заезда >= дате выезда")
    print("╚" + "═" * 68 + "╝")
    print()
    
    reset_state()
    checks = create_booking(102, "Сидоров Сергей", "20 03 2024", "15 03 2024")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 5: Ошибка — одна ночь (дата заезда = выезда)
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 5: ОШИБКА — одинаковые даты заезда и выезда")
    print("╚" + "═" * 68 + "╝")
    print()
    
    checks = create_booking(103, "Кузнецова Анна", "20 03 2024", "20 03 2024")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 6: Ошибка — слишком ранняя дата (до 15.01.2023)
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 6: ОШИБКА — дата заезда слишком рано")
    print("╚" + "═" * 68 + "╝")
    print()
    
    checks = create_booking(104, "Борисов Дмитрий", "10 01 2023", "15 01 2023")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 7: Успешное бронирование с пересечением дат
    print("╔" + "═" * 68 + "╗")
    print("║ ДЕМО 7: Проверка пересечения дат разных броней")
    print("╚" + "═" * 68 + "╝")
    print()
    
    reset_state()
    
    # Сначала создаем одну бронь на комнату 101
    checks = create_booking(101, "Смирнов Алексей", "10 04 2024", "15 04 2024")
    print("Бронь 1: Смирнов (10.04.2024 — 15.04.2024)")
    for check in checks:
        print(check['message'])
    print()
    
    # Пробуем создать вторую бронь на ту же комнату с пересечением дат
    checks = create_booking(101, "Васильев Владимир", "12 04 2024", "20 04 2024")
    print("Бронь 2: Васильев (12.04.2024 — 20.04.2024) — ДАТА ПЕРЕСЕКАЕТСЯ!")
    for check in checks:
        print(check['message'])
    print()
    
    # Пример 8: Успешное бронирование без пересечения (после выезда первой брони)
    reset_state()
    checks = create_booking(101, "Смирнов Алексей", "10 04 2024", "15 04 2024")
    print("Бронь 1: Смирнов (10.04.2024 — 15.04.2024)")
    for check in checks:
        print(check['message'])
    
    # Вторая бронь начинается ПОСЛЕ выезда первой
    checks = create_booking(101, "Васильев Владимир", "16 04 2024", "25 04 2024")
    print()
    print("Бронь 2: Васильев (16.04.2024 — 25.04.2024) — без пересечения!")
    for check in checks:
        print(check['message'])
    print()


if __name__ == "__main__":
    main()
