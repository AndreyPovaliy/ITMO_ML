# Файл: booking_system.py - Система бронирования с ручными проверками
# Используются только базовые типы: list, dict

from common import available_rooms, bookings, is_room_available


def add_room(room_number, floor, capacity):
    """
    Добавить новую комнату в систему.
    
    Аргументы:
        room_number (int): Номер комнаты
        floor (int): Этаж
        capacity (int): Максимальная вместимость
    
    Возвращает: True если успешно, False если номер уже занят или данные невалидны
    """
    # Проверка 1: Комната уже существует в списке доступных
    if room_number in available_rooms:
        print(f"❌ ОШИБКА: Номер {room_number} уже занят!")
        return False
    
    # Проверка 2: Номер должен быть положительным целым числом
    if not isinstance(room_number, int) or room_number <= 0:
        print(f"❌ ОШИБКА: Номер комнаты должен быть положительным целым числом!")
        return False
    
    # Проверка 3: Этаж должен быть натуральным числом
    if not isinstance(floor, int) or floor < 1:
        print(f"❌ ОШИБКА: Этаж должен быть натуральным числом (>= 1)!")
        return False
    
    # Проверка 4: Вместимость должна быть положительным целым числом
    if not isinstance(capacity, int) or capacity < 1:
        print(f"❌ ОШИБКА: Вместимость должна быть положительным целым числом!")
        return False
    
    # Добавляем комнату
    available_rooms[room_number] = {
        'id': room_number,
        'floor': floor,
        'capacity': capacity
    }
    
    print(f"✅ УСПЕХ: Комната {room_number} успешно добавлена!")
    return True


def create_booking(room_number, guest_name, check_in, check_out):
    """
    Создать бронь номера комнаты.
    
    Аргументы:
        room_number (int): Номер комнаты
        guest_name (str): Имя гостя
        check_in (str): Дата заезда в формате "ДД ММ ГГГГ"
        check_out (str): Дата выезда в формате "ДД ММ ГГГГ"
    
    Возвращает: Список проверок [{'passed': bool, 'message': str}]
    """
    # Создание списка результатов проверки
    checks = []
    is_valid = True
    
    # Проверка 1: Комната существует и доступна для бронирования на указанные даты
    if not is_room_available(room_number, check_in, check_out):
        checks.append({
            'passed': False,
            'message': f"❌ ОШИБКА: Номер {room_number} занят в выбранные даты!"
        })
        is_valid = False
    else:
        checks.append({
            'passed': True,
            'message': "✅ Комната свободна на указанные даты"
        })
    
    # Проверка 2: Имя гостя не пустое
    if not guest_name or not isinstance(guest_name, str) or len(guest_name.strip()) == 0:
        checks.append({
            'passed': False,
            'message': "❌ ОШИБКА: Имя гостя не может быть пустым!"
        })
        is_valid = False
    else:
        checks.append({
            'passed': True,
            'message': f"✅ Имя гостя введено корректно: {guest_name}"
        })
    
    # Проверка 3: Дата заезда не раньше даты выезда
    if check_in >= check_out:
        checks.append({
            'passed': False,
            'message': f"❌ ОШИБКА: Дата заезда ({check_in}) должна быть РАНЬШЕ даты выезда ({check_out})!"
        })
        is_valid = False
    else:
        checks.append({
            'passed': True,
            'message': "✅ Даты бронирования корректны"
        })
    
    # Проверка 4: Дата заезда в разумных пределах (не раньше 2023 года)
    if check_in < '15 01 2023':
        checks.append({
            'passed': False,
            'message': f"❌ ОШИБКА: Дата заезда слишком рано! ({check_in})"
        })
        is_valid = False
    else:
        checks.append({
            'passed': True,
            'message': "✅ Дата заезда в приемлемых пределах"
        })
    
    # Проверка 5: Длительность не менее 1 ночи
    if check_in == check_out:
        checks.append({
            'passed': False,
            'message': f"❌ ОШИБКА: Дата заезда и выезда совпадают! Должен быть минимум 1 ночь!"
        })
        is_valid = False
    else:
        checks.append({
            'passed': True,
            'message': "✅ Длительность бронирования >= 1 ночи"
        })
    
    # Если все проверки пройдены — создаем бронь
    if is_valid:
        # Генерация уникального ID брони (последний ID + 1)
        max_id = 0
        for b in bookings:
            if 'id' in b and isinstance(b['id'], int):
                max_id = max(max_id, b['id'])
        
        booking_id = max_id + 1
        
        # Создаем словарь брони
        new_booking = {
            'id': booking_id,
            'room_number': room_number,
            'guest_name': guest_name,
            'check_in': check_in,
            'check_out': check_out,
            'status': 'confirmed'
        }
        
        # Добавляем в список всех броней
        bookings.append(new_booking)
        
        # Удаляем комнату из доступных (помечаем как занятую)
        del available_rooms[room_number]
        
        # Формируем итоговое сообщение с успехом
        success_checks = []
        for check in checks:
            if check['passed']:
                success_checks.append(check['message'])
        
        checks.append({
            'passed': True,
            'message': f"✅ БРОНИРОВАНИЕ УСПЕШНО! ID={booking_id}, Номер={room_number}, Гость={guest_name}"
        })
    
    return checks


def get_all_bookings():
    """Вернуть список всех активных броней"""
    result = []
    for b in bookings:
        if b['status'] == 'cancelled':
            continue
        result.append(b)
    return result
