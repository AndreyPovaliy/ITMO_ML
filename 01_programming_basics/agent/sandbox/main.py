#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Файл: main.py - Главный файл с REPL и примерами использования
Система бронирования номеров в режиме интерактивного цикла (REPL)
Использует только чистый Python без внешних библиотек
"""

from common import get_all_rooms, available_rooms
from booking_system import add_room, create_booking, get_all_bookings


def print_header():
    """Вывести заголовок программы"""
    print("=" * 60)
    print("🏢 СИСТЕМА БРОНИРОВАНИЯ НОМЕРОВ")
    print("=" * 60)
    print()


def print_menu():
    """Вывести меню основных команд"""
    print("1. Список доступных комнат")
    print("2. Добавить новую комнату (add_room)")
    print("3. Создать бронь номера (create_booking)")
    print("4. Показать все активные брони")
    print("5. Выход")
    print("-" * 60)


def main():
    """Главный REPL цикл"""
    print_header()
    
    # Сначала показываем текущие доступные комнаты
    rooms = get_all_rooms()
    print(f"📋 ИСХОДНОЕ СОСТОЯНИЕ: {len(rooms)} доступно комнат")
    for room_num in rooms:
        info = available_rooms[room_num]
        print(f"   Номер {room_num}, Этаж {info['floor']}, Вместимость {info['capacity']} чел.")
    print()
    
    # Цикл REPL
    while True:
        print_menu()
        
        # Получаем команду от пользователя
        try:
            user_input = input("Введите номер команды: ").strip()
        except EOFError:
            break
        except KeyboardInterrupt:
            print("\n⚠️  Интеракция прервана пользователем.")
            break
        
        if not user_input:
            print("❌ ОШИБКА: Введите команду!")
            continue
        
        # Парсим команду
        try:
            cmd_num = int(user_input)
        except ValueError:
            print(f"❌ ОШИБКА: '{user_input}' — некорректная команда!")
            print("Должна быть введена цифра 1-5.")
            continue
        
        # Выполняем соответствующую команду
        if cmd_num == 1:
            list_rooms()
        
        elif cmd_num == 2:
            add_new_room()
        
        elif cmd_num == 3:
            make_booking()
        
        elif cmd_num == 4:
            show_bookings()
        
        elif cmd_num == 5:
            print("\n👋 До свидания! Спасибо за использование.")
            break
        
        else:
            print(f"❌ ОШИБКА: Команда {cmd_num} не существует!")


def list_rooms():
    """Вывести список доступных комнат"""
    rooms = get_all_rooms()
    if not rooms:
        print("📝 Доступные комнаты: НЕТ")
        return
    
    print(f"📋 Список из {len(rooms)} доступных комнат:")
    for room_num in sorted(rooms):
        info = available_rooms[room_num]
        print(f"   • №{room_num} (Этаж {info['floor']}, Вместимость {info['capacity']} чел.)")


def add_new_room():
    """Взаимодействие по добавлению комнаты"""
    print()
    print("💡 Добавление комнаты:")
    
    # Получаем номер комнаты
    try:
        room_num = input("Номер комнаты: ").strip()
        room_num = int(room_num)
        
        floor_str = input("Этаж: ").strip()
        floor = int(floor_str)
        
        capacity_str = input("Вместимость (чел.): ").strip()
        capacity = int(capacity_str)
    except ValueError as e:
        print(f"❌ ОШИБКА ввода: {e}")
        return
    
    # Вызываем функцию add_room и показываем результат
    result = add_room(room_num, floor, capacity)
    if not result:
        return  # Если добавление не удалось, завершаем


def make_booking():
    """Взаимодействие по созданию брони"""
    print()
    print("💡 Создание брони:")
    
    rooms = get_all_rooms()
    if not rooms:
        print("❌ ОШИБКА: Нет доступных комнат для бронирования!")
        return
    
    # Получаем номер комнаты
    try:
        room_num_str = input("Номер комнаты: ").strip()
        room_num = int(room_num_str)
        
        guest_name = input("Имя гостя: ").strip()
        check_in_str = input("Дата заезда (ДД ММ ГГГГ): ").strip()
        check_out_str = input("Дата выезда (ДД ММ ГГГГ): ").strip()
    except ValueError as e:
        print(f"❌ ОШИБКА ввода: {e}")
        return
    
    # Проверяем, существует ли номер комнаты
    if not available_rooms.get(room_num):
        print(f"❌ ОШИБКА: Номер {room_num} не найден!")
        return
    
    # Вызываем функцию create_booking и показываем результат
    checks = create_booking(room_num, guest_name, check_in_str, check_out_str)
    
    if len(checks) > 0 and not any(c['passed'] for c in checks):
        print("\n⛔ Бронирование НЕ выполнено — все проверки пройдены!")


def show_bookings():
    """Показать все активные брони"""
    bookings_list = get_all_bookings()
    
    if not bookings_list:
        print("📝 Активные брони: НЕТ")
        return
    
    print(f"📋 Список из {len(bookings_list)} активных броней:")
    for booking in sorted(bookings_list, key=lambda x: x['id']):
        print(f"   • ID={booking['id']}, Номер={booking['room_number']}")
        print(f"     Гость: {booking['guest_name']}")
        print(f"     Даты: {booking['check_in']} — {booking['check_out']}")


if __name__ == "__main__":
    main()
