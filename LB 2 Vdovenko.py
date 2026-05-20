from abc import ABC, abstractmethod

# --- Завдання 1. Класова ієрархія ---
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def get_info(self):
        return f"Транспортний засіб: {self.brand} {self.model}"

    def __str__(self):
        return f"[{self.brand} {self.model}]"

class Car(Vehicle):
    def __init__(self, brand, model, transmission):
        super().__init__(brand, model)
        self.transmission = transmission

    def get_info(self):
        return f"Автомобіль {self.brand} {self.model}, КПП: {self.transmission}"

class Motorcycle(Vehicle):
    def __init__(self, brand, model, type_moto):
        super().__init__(brand, model)
        self.type_moto = type_moto

    def get_info(self):
        return f"Мотоцикл {self.brand} {self.model}, Тип: {self.type_moto}"

class Bus(Vehicle):
    def __init__(self, brand, model, capacity):
        super().__init__(brand, model)
        self.capacity = capacity

    def get_info(self):
        return f"Автобус {self.brand} {self.model}, Місткість: {self.capacity} місць"

def task_1():
    print("--- Завдання 1 ---")
    fleet = [
        Car("Mercedes-Benz", "W210", "4-ст АКПП"),
        Motorcycle("Honda", "CB500", "Naked"),
        Bus("Богдан", "А092", 43)
    ]

    for vehicle in fleet:
        print(vehicle.get_info())

    print("Чи є fleet[0] екземпляром Car?", isinstance(fleet[0], Car))
    print("Чи є Car підкласом Vehicle?", issubclass(Car, Vehicle))
    print()


# --- Завдання 2. Інкапсуляція ---
class TemperatureSensor:
    def __init__(self, location, initial_temp):
        self._location = location
        self.__temperature = None
        self.temperature = initial_temp 

    @property
    def temperature(self):
        return self.__temperature

    @temperature.setter
    def temperature(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Температура має бути числом")
        if not (-50 <= value <= 150):
            raise ValueError("Температура виходить за межі робочого діапазону датчика (-50...150)")
        self.__temperature = value

    @property
    def is_critical(self):
        return self.__temperature > 100 or self.__temperature < 0

def task_2():
    print("--- Завдання 2 ---")
    sensor = TemperatureSensor("Двигун", 85)
    print(f"Датчик: {sensor._location}, Температура: {sensor.temperature}, Критична: {sensor.is_critical}")
    
    sensor.temperature = 105
    print(f"Нова температура: {sensor.temperature}, Критична: {sensor.is_critical}")

    try:
        sensor.temperature = 200
    except ValueError as e:
        print("Помилка валідації:", e)

    try:
        sensor.temperature = "гаряче"
    except TypeError as e:
        print("Помилка типу:", e)

    try:
        print(sensor.__temperature)
    except AttributeError:
        print("Прямий доступ до __temperature заблоковано.")
        print("Доступ через name mangling:", sensor._TemperatureSensor__temperature)
    print()


# --- Завдання 3. Магічні методи ---
class TimeInterval:
    def __init__(self, hours, minutes):
        total = hours * 60 + minutes
        self.hours = total // 60
        self.minutes = total % 60

    def __str__(self):
        return f"{self.hours} год {self.minutes} хв"

    def __repr__(self):
        return f"TimeInterval({self.hours}, {self.minutes})"

    def __add__(self, other):
        return TimeInterval(self.hours + other.hours, self.minutes + other.minutes)

    def __sub__(self, other):
        total1 = self.hours * 60 + self.minutes
        total2 = other.hours * 60 + other.minutes
        diff = max(0, total1 - total2)
        return TimeInterval(0, diff)

    def __eq__(self, other):
        return self.hours == other.hours and self.minutes == other.minutes

    def __len__(self):
        return self.hours * 60 + self.minutes

def task_3():
    print("--- Завдання 3 ---")
    t1 = TimeInterval(1, 45)
    t2 = TimeInterval(0, 30)
    
    print("str:", str(t1))
    print("repr:", repr(t1))
    print("Додавання (t1 + t2):", t1 + t2)
    print("Віднімання (t1 - t2):", t1 - t2)
    print("Порівняння (t1 == t2):", t1 == t2)
    print("Довжина в хвилинах len(t1):", len(t1))
    print()


# --- Завдання 4. Абстрактні класи та композиція ---
class AuditLogger:
    def log(self, message):
        print(f"[АУДИТ]: {message}")

class ServiceDeskTicket(ABC):
    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        self.logger = AuditLogger() 

    @property
    @abstractmethod
    def priority(self):
        pass

    @abstractmethod
    def process_ticket(self):
        pass

    @abstractmethod
    def assign_executor(self, executor_name):
        pass

    def close_ticket(self):
        self.logger.log(f"Заявка {self.ticket_id} закрита.")

class BugTicket(ServiceDeskTicket):
    @property
    def priority(self):
        return "Високий (Інцидент)"

    def process_ticket(self):
        self.logger.log(f"Обробка баг-репорту {self.ticket_id}. Пріоритет: {self.priority}")

    def assign_executor(self, executor_name):
        self.logger.log(f"Баг {self.ticket_id} призначено на розробника: {executor_name}")

class RequestTicket(ServiceDeskTicket):
    @property
    def priority(self):
        return "Низький (Обслуговування)"

    def process_ticket(self):
        self.logger.log(f"Обробка запиту на обслуговування {self.ticket_id}. Пріоритет: {self.priority}")

    def assign_executor(self, executor_name):
        self.logger.log(f"Запит {self.ticket_id} призначено на аналітика: {executor_name}")

def task_4():
    print("--- Завдання 4 ---")
    try:
        base = ServiceDeskTicket(1)
    except TypeError as e:
        print("Помилка створення абстрактного класу:", e)

    bug = BugTicket("SD-101")
    req = RequestTicket("SD-102")

    for ticket in (bug, req):
        ticket.process_ticket()
        ticket.assign_executor("Іванов І.")
        ticket.close_ticket()
    print()


# --- Завдання 5. Паттерн Strategy ---
class DeliveryStrategy(ABC):
    @abstractmethod
    def calculate_cost(self, distance):
        pass

class CourierDelivery(DeliveryStrategy):
    def calculate_