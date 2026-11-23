# Система бронирования - Чистый Python (без внешних библиотек)

# Глобальные структуры данных
rooms = {}  # Номер -> {"этаж": X, "доступно": True}
bookings = []  # Список всех броней: [{"номер": ..., "гость": ..., "дата_начала": ..., "дата_конца": ..., "время_поезда": ...}]

def add_room(number=None, floor=None):
    """
    Функция добавления номера в систему.
    
    Аргументы:
        number - номер комнаты (обязательно)
        floor - этаж комнаты (по умолчанию 1)
        
    Возвращает: True если добавлено успешно, False если ошибка
    """
    global rooms
    
    # Проверка 1: Номер не должен быть указан
    if number is None or number == "":
        print("❌ Ошибка: Номер комнаты не указан!")
        return False
    
    # Проверка 2: Номер уже существует в системе
    if number in rooms:
        print(f"❌ Ошибка: Номер {number} уже существует в системе!")
        return False
    
    # Добавление номера
    try:
        floor = int(floor) if floor is not None else 1
        if floor < 1:
            raise ValueError("Этаж должен быть >= 1")
        
        rooms[number] = {"этаж": floor, "доступно": True}
        print(f"✅ Номер {number} на этаже {floor} добавлен успешно!")
        return True
    except ValueError as e:
        print(f"❌ Ошибка: {e}")
        return False

def create_booking(number=None, guest=None, start_date=None, end_date=None, train_time=None):
    """
    Функция создания брони.
    
    Аргументы:
        number - номер комнаты (обязательно)
        guest - имя гостя (обязательно)
        start_date - дата начала (формат DD.MM.YYYY) (обязательно)
        end_date - дата окончания (формат DD.MM.YYYY) (обязательно)
        train_time - время поезда (формат HH:MM) (необязательно, по умолчанию 10:00)
        
    Возвращает: True если бронь создана успешно, False если ошибка
    """
    global bookings
    
    # ========== ВЕРИФИКАЦИЯ И ВХОДНЫХ ДАННЫХ ==========
    
    # Проверка 1: Номер комнаты должен быть указан
    if number is None or number == "":
        print("❌ Ошибка: Номер комнаты не указан!")
        return False
    
    # Проверка 2: Номер должен существовать в системе номеров
    if number not in rooms:
        print(f"❌ Ошибка: Номер {number} не найден в системе!")
        return False
    
    # Проверка 3: Номер должен быть доступен (не занято)
    if not rooms[number]["доступно"]:
        print(f"❌ Ошибка: Номер {number} уже занят!")
        return False
    
    # Проверка 4: Имя гостя должно быть указано
    if guest is None or guest == "":
        print("❌ Ошибка: Имя гостя не указано!")
        return False
    
    # Проверка 5: Дата начала должна быть указана
    if start_date is None or start_date == "":
        print("❌ Ошибка: Дата начала не указана!")
        return False
    
    # Проверка 6: Дата конца должна быть указана
    if end_date is None or end_date == "":
        print("❌ Ошибка: Дата окончания не указана!")
        return False
    
    # Проверка 7: Время поезда должно быть указано в правильном формате (HH:MM)
    if train_time is None or train_time == "":
        train_time = "10:00"  # Значение по умолчанию
    else:
        hours, minutes = train_time.split(":")
        h = int(hours)
        m = int(minutes)
        
        if h < 0 or h > 23:
            print(f"❌ Ошибка: Час {h} выходит за пределы 0-23!")
            return False
        if m < 0 or m > 59:
            print(f"❌ Ошибка: Минуты {m} должны быть в пределах 0-59!")
            return False
    
    # ========== ВЕРИФИКАЦИЯ ДАТ И ВРЕМЕНИ ==========
    
    # Проверка 8: Дата конца должна быть не раньше даты начала
    if start_date > end_date:
        print(f"❌ Ошибка: Дата окончания ({end_date}) должна быть после или равна дате начала ({start_date})!")
        return False
    
    # Проверка 9: Даты должны быть в формате DD.MM.YYYY
    try:
        day_start, month_start, year_start = start_date.split(".")
        day_start, month_start = int(day_start), int(month_start)
        
        day_end, month_end, year_end = end_date.split(".")
        day_end, month_end = int(day_end), int(month_end)
    except ValueError as e:
        print(f"❌ Ошибка: Даты должны быть в формате DD.MM.YYYY! {e}")
        return False
    
    # Проверка 10: Месяц должен быть 1-12, день - 1-31
    if month_start < 1 or month_start > 12:
        print(f"❌ Ошибка: Месяц {month_start} должен быть от 1 до 12!")
        return False
    if day_start < 1 or day_start > 31:
        print(f"❌ Ошибка: День {day_start} должен быть от 1 до 31!")
        return False
    
    if month_end < 1 or month_end > 12:
        print(f"❌ Ошибка: Месяц {month_end} должен быть от 1 до 12!")
        return False
    if day_end < 1 or day_end > 31:
        print(f"❌ Ошибка: День {day_end} должен быть от 1 до 31!")
        return False
    
    # Проверка 11: Проверяем дни в разных месяцах (упрощенно)
    if month_start == 2 and day_start > 28:
        print("❌ Ошибка: Февраль не может иметь больше 28 дней!")
        return False
    elif (month_start == 4 or month_start == 6 or 
          month_start == 9 or month_start == 11) and day_start > 30:
        print(f"❌ Ошибка: Месяц {month_start} не может иметь больше 30 дней!")
        return False
    
    if month_end == 2 and day_end > 28:
        print("❌ Ошибка: Февраль не может иметь больше 28 дней!")
        return False
    elif (month_end == 4 or month_end == 6 or 
          month_end == 9 or month_end == 11) and day_end > 30:
        print(f"❌ Ошибка: Месяц {month_end} не может иметь больше 30 дней!")
        return False
    
    # ========== ПРОВЕРКА ПЕРЕСЕЧЕНИЯ ДАТ И ВРЕМЕНИ ==========
    
    # Преобразование дат в дни года для сравнения (упрощенная проверка)
    def date_to_day_of_year(d):
        try:
            day, month, year = map(int, d.split("."))
            # Упрощенный расчет дня года без високосных лет
            if month <= 2:
                days_in_month = [31, 28, 31]
            else:
                days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            
            day_of_year = sum(days_in_month[:month-1]) + day
            return day_of_year, year
            
        except:
            return None, None
    
    day_start, year_start = date_to_day_of_year(start_date)
    day_end, year_end = date_to_day_of_year(end_date)
    
    # Проверка 12: Даты должны быть в одном году или конец в следующем году
    if day_start is not None and day_end is not None:
        if year_start != year_end:
            print("❌ Ошибка: Нельзя бронировать номер на разные годы (без проверки високосных лет)!")
            return False
        elif day_start >= day_end:
            print(f"❌ Ошибка: Дата окончания ({end_date}) должна быть ПЕРЕ датами начала ({start_date}) в пределах года!")
            return False
    
    # ========== СОВПАДЕНИЕ БРОНИЙ ==========
    
    # Проверка 13: Нельзя пересекаться по датам с другими бронями (для этого номера)
    for booking in bookings:
        if booking["номер"] == number:
            continue  # Пропускаем эту же бронь
            
        # Получаем даты других броней
        b_start = booking["дата_начала"]
        b_end = booking["дата_конца"]
        
        # Если дата начала новой брони попадает в диапазон другой брони - ошибка
        if start_date >= b_start and start_date <= b_end:
            print(f"❌ Ошибка: Бронь {start_date} пересекается с существующей бронью номера {number} на период {b_start} - {b_end}!")
            return False
    
    # Проверка 14: Нельзя пересекаться по датам с другими бронями (для другой брони)
    for booking in bookings:
        if booking["номер"] != number:
            b_start = booking["дата_начала"]
            b_end = booking["дата_конца"]
            
            # Если дата конца новой брони попадает в диапазон другой брони - ошибка
            if end_date >= b_start and end_date <= b_end:
                print(f"❌ Ошибка: Бронь {end_date} пересекается с существующей бронью номера {booking['номер']} на период {b_start} - {b_end}!")
                return False
    
    # ========== СОЗДАНИЕ БРОНИ ==========
    
    booking = {
        "номер": number,
        "гость": guest,
        "дата_начала": start_date,
        "дата_конца": end_date,
        "время_поезда": train_time,
        "статус": "бронь"
    }
    
    bookings.append(booking)
    
    # Помечаем номер как занятый
    rooms[number]["доступно"] = False
    
    print(f"\n{'='*60}")
    print(f"✅ БРОНЬ СОЗДАНА УСПЕШНО!")
    print(f"{'='*60}")
    print(f"📋 Номер: {number} ({booking['дата_начала']} - {booking['дата_конца']})")
    print(f"👤 Гость: {guest}")
    print(f"⏰ Время поезда: {train_time}")
    month_start = int(start_date.split('.')[1])
    month_end = int(end_date.split('.')[1])
    cost = 2000 if month_start == month_end else 3000
    print(f"💰 Стоимость: {cost} руб.")
    print(f"{'='*60}\n")
    
    return True

def show_bookings():
    """Показать все брони"""
    if len(bookings) == 0:
        print("Нет активных броней.")
        return
    
    print("\n" + "="*60)
    print("📋 ВСЕ АКТИВНЫЕ БРОНИ:")
    print("="*60)
    
    for i, booking in enumerate(bookings, 1):
        print(f"{i}. №{booking['номер']}, {booking['гость']}")
        print(f"   Период: {booking['дата_начала']} - {booking['дата_конца']}")
        print(f"   Время поезда: {booking['время_поезда']}")
        print()

def show_rooms():
    """Показать все номера"""
    if len(rooms) == 0:
        print("Нет номеров в системе.")
        return
    
    print("\n" + "="*60)
    print("🏨 ВСЕ НОМЕРА:")
    print("="*60)
    
    for number, info in rooms.items():
        status = "☑️ ЗАНЯТ" if not info["доступно"] else "⬜ СВОБОДЕН"
        print(f"{number} - Этаж: {info['этаж']} - Статус: {status}")
    print()

# ========== ТЕСТЫ ПРОГРАММЫ ==========

if __name__ == "__main__":
    print("="*60)
    print("СИСТЕМА БРОНИРОВАНИЯ - КОНСОЛЬНАЯ ПРОГРАММА")
    print("="*60)
    
    # === Примеры успешного добавления номеров ===
    print("\n--- ДОБАВЛЕНИЕ НОМЕРОВ ---")
    add_room("101", 2)
    add_room(5, 3)
    add_room("203", 2)
    
    # === Примеры успешного создания брони ===
    print("\n--- УСПЕШНЫЕ БРОНИРОВАНИЯ ---")
    create_booking(number="101", guest="Иван Иванов", start_date="25.06.2024", end_date="27.06.2024", train_time="08:30")
    create_booking(number=5, guest="Мария Петрова", start_date="28.06.2024", end_date="30.06.2024", train_time="14:15")
    
    # === Примеры ОШИБОК ===
    
    print("\n--- ПРОВЕРКА ОШИБОК (Пересечение дат) ---")
    
    # Ошибка 1: Попытка забронировать уже занятый номер
    create_booking(number="101", guest="Петр Сидоров", start_date="26.06.2024", end_date="27.06.2024", train_time="10:00")
    
    # Ошибка 2: Попытка пересечься с другой броней
    create_booking(number="203", guest="Анна Смирнова", start_date="25.06.2024", end_date="27.06.2024", train_time="12:00")
    
    # Ошибка 3: Дата конца раньше даты начала
    create_booking(number="101", guest="Алексей Волков", start_date="28.06.2024", end_date="25.06.2024", train_time="10:00")
    
    # Ошибка 4: Неверный формат даты
    create_booking(number="101", guest="Ольга Новикова", start_date="28-06-2024", end_date="30.06.2024", train_time="10:00")
    
    # Ошибка 5: Дата за пределами месяца (день 32)
    create_booking(number="101", guest="Сергей Орлов", start_date="32.06.2024", end_date="01.07.2024", train_time="10:00")
    
    # Ошибка 6: Месяц за пределами 1-12
    create_booking(number="101", guest="Елена Кузнецова", start_date="30.13.2024", end_date="05.07.2024", train_time="10:00")
    
    # Ошибка 7: Неверное время (минуты > 59)
    create_booking(number="101", guest="Дмитрий Потапов", start_date="28.06.2024", end_date="30.06.2024", train_time="25:45")
    
    # Ошибка 8: Неверное время (часы < 0)
    create_booking(number="101", guest="Екатерина Соколова", start_date="28.06.2024", end_date="30.06.2024", train_time="-5:30")
    
    # === Показ результатов ===
    show_bookings()
    show_rooms()
