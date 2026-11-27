# Файл: common.py - Общее управление комнатами
# Используются только базовые типы: list, dict

# Список доступных номеров комнат (dict: номер -> {id, floor, capacity})
available_rooms = {
    101: {'id': 101, 'floor': 2, 'capacity': 2},
    102: {'id': 102, 'floor': 2, 'capacity': 4},
    103: {'id': 103, 'floor': 3, 'capacity': 2},
    104: {'id': 104, 'floor': 3, 'capacity': 6}
}

# Список всех броней (list: [booking_info])
bookings = []
# Бронь: {'id': booking_id, 'room_number': int, 'guest_name': str, 
#          'check_in': str, 'check_out': str, 'status': 'confirmed'/'cancelled'}


def get_all_rooms():
    """Вернуть список всех доступных комнат"""
    return list(available_rooms.keys())


def get_room_info(room_number):
    """Вернуть информацию о номере комнаты по его номеру"""
    if room_number in available_rooms:
        return available_rooms[room_number]
    return None


def is_room_available(room_number, check_in_date, check_out_date):
    """Проверить, свободна ли комната на указанные даты (время)"""
    # Если номера нет в списке доступных — комната не доступна
    if not get_room_info(room_number):
        return False
    
    # Проверка: есть ли уже активные брони на эту комнату на эти даты
    for booking in bookings:
        if booking['room_number'] == room_number and booking['status'] != 'cancelled':
            check_in = booking['check_in']
            check_out = booking['check_out']
            
            # Прямая пересеченность дат (если даты пересекаются)
            # Чек-ин новой брони не должен быть <= чек-аута старой и наоборот
            if check_in <= check_out or check_out <= check_in:
                continue  # Бронь корректна, пропускаем
            
            # Проверка на пересечение с чек-ин другой брони
            if not (check_out < check_in or check_in > booking['check_out']):
                return False
    
    return True
