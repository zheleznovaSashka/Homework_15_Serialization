"""
Задание 1: Класс «Автомобиль» с упаковкой/распаковкой в JSON и Pickle.
Для JSON используется обычный метод (dump/load).
"""

import json
import pickle


class Car:
    """
    Класс Автомобиль.

    Атрибуты:
        brand (str): Марка автомобиля
        model (str): Модель автомобиля
        year (int): Год выпуска
        mileage (float): Пробег в км

    Методы:
        start_engine(): Запуск двигателя
        drive(km): Проехать указанное расстояние
    """

    def __init__(self, brand: str, model: str, year: int, mileage: float = 0):
        """
        Инициализация автомобиля.

        Args:
            brand: Марка автомобиля
            model: Модель автомобиля
            year: Год выпуска
            mileage: Пробег в км (по умолчанию 0)
        """
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage

    def start_engine(self) -> str:
        """Запуск двигателя."""
        return f"Двигатель {self.brand} {self.model} запущен!"

    def drive(self, km: float) -> None:
        """
        Проехать указанное расстояние.

        Args:
            km: Расстояние в км
        """
        if km <= 0:
            print("Расстояние должно быть положительным!")
            return
        self.mileage += km
        print(f"Проехали {km} км. Общий пробег: {self.mileage} км")

    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.year} г.) - Пробег: {self.mileage} км"

    # ============ УПАКОВКА И РАСПАКОВКА ============

    def to_dict(self) -> dict:
        """
        Преобразование объекта в словарь для JSON.

        Returns:
            dict: Словарь с данными автомобиля
        """
        return {
            "brand": self.brand,
            "model": self.model,
            "year": self.year,
            "mileage": self.mileage
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Car':
        """
        Создание объекта из словаря.

        Args:
            data: Словарь с данными автомобиля

        Returns:
            Car: Объект автомобиля
        """
        return cls(
            brand=data["brand"],
            model=data["model"],
            year=data["year"],
            mileage=data.get("mileage", 0)
        )

    def save_to_json(self, filename: str) -> bool:
        """
        Сохранение объекта в JSON файл.

        Args:
            filename: Имя файла

        Returns:
            bool: True если успешно
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.to_dict(), f, ensure_ascii=False, indent=4)
            print(f"Автомобиль сохранён в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @classmethod
    def load_from_json(cls, filename: str) -> 'Car':
        """
        Загрузка объекта из JSON файла.

        Args:
            filename: Имя файла

        Returns:
            Car: Объект автомобиля или None
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"Автомобиль загружен из {filename}")
            return cls.from_dict(data)
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None

    def save_to_pickle(self, filename: str) -> bool:
        """
        Сохранение объекта в Pickle файл.

        Args:
            filename: Имя файла

        Returns:
            bool: True если успешно
        """
        try:
            with open(filename, 'wb') as f:
                pickle.dump(self, f)
            print(f"Автомобиль сохранён в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @classmethod
    def load_from_pickle(cls, filename: str) -> 'Car':
        """
        Загрузка объекта из Pickle файла.

        Args:
            filename: Имя файла

        Returns:
            Car: Объект автомобиля или None
        """
        try:
            with open(filename, 'rb') as f:
                car = pickle.load(f)
            print(f"Автомобиль загружен из {filename}")
            return car
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None


# Демонстрация работы
if __name__ == "__main__":
    print("ЗАДАНИЕ 1: КЛАСС АВТОМОБИЛЬ")

    # Создаём автомобиль
    car1 = Car("Toyota", "Camry", 2022, 15000)
    print(f"\nСоздан: {car1}")
    print(car1.start_engine())
    car1.drive(500)

    # Сохранение в JSON
    print("\n--- Сохранение в JSON ---")
    car1.save_to_json("car.json")

    # Загрузка из JSON
    print("\n--- Загрузка из JSON ---")
    car2 = Car.load_from_json("car.json")
    if car2:
        print(f"Загружен: {car2}")

    # Сохранение в Pickle
    print("\n--- Сохранение в Pickle ---")
    car1.save_to_pickle("car.pkl")

    # Загрузка из Pickle
    print("\n--- Загрузка из Pickle ---")
    car3 = Car.load_from_pickle("car.pkl")
    if car3:
        print(f"Загружен: {car3}")
        print(car3.start_engine())