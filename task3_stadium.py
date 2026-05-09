"""
Задание 3: Класс «Стадион» с упаковкой/распаковкой.
Для JSON используется паттерн Adapter.
"""

import json
import pickle


class Stadium:
    """
    Класс Стадион.

    Атрибуты:
        name (str): Название стадиона
        city (str): Город
        capacity (int): Вместимость
        built_year (int): Год постройки

    Методы:
        open_stadium(): Открыть стадион
        hold_event(): Провести мероприятие
    """

    def __init__(self, name: str, city: str, capacity: int, built_year: int):
        """
        Инициализация стадиона.
        """
        self.name = name
        self.city = city
        self.capacity = capacity
        self.built_year = built_year
        self.is_open = False

    def open_stadium(self) -> str:
        """Открыть стадион."""
        self.is_open = True
        return f"Стадион '{self.name}' открыт для посетителей!"

    def hold_event(self, event_name: str) -> str:
        """
        Провести мероприятие на стадионе.

        Args:
            event_name: Название мероприятия
        """
        if not self.is_open:
            return "Стадион закрыт! Сначала откройте стадион."
        return f"На стадионе '{self.name}' проходит мероприятие: {event_name}!"

    def __str__(self) -> str:
        return f"🏟️ {self.name} ({self.city}) - Вместимость: {self.capacity} чел., {self.built_year} г."


# ============ ADAPTER ДЛЯ JSON ============

class StadiumAdapter:
    """
    Адаптер для сериализации/десериализации Stadium в JSON.
    """

    @staticmethod
    def to_dict(stadium: Stadium) -> dict:
        """
        Преобразование Stadium в словарь.

        Args:
            stadium: Объект стадиона

        Returns:
            dict: Словарь с данными
        """
        return {
            "name": stadium.name,
            "city": stadium.city,
            "capacity": stadium.capacity,
            "built_year": stadium.built_year,
            "is_open": stadium.is_open
        }

    @staticmethod
    def from_dict(data: dict) -> Stadium:
        """
        Создание Stadium из словаря.

        Args:
            data: Словарь с данными

        Returns:
            Stadium: Объект стадиона
        """
        stadium = Stadium(
            name=data["name"],
            city=data["city"],
            capacity=data["capacity"],
            built_year=data["built_year"]
        )
        stadium.is_open = data.get("is_open", False)
        return stadium

    @staticmethod
    def save_to_json(stadium: Stadium, filename: str) -> bool:
        """
        Сохранение стадиона в JSON через адаптер.
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(StadiumAdapter.to_dict(stadium), f, ensure_ascii=False, indent=4)
            print(f"Стадион сохранён в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @staticmethod
    def load_from_json(filename: str) -> Stadium:
        """
        Загрузка стадиона из JSON через адаптер.
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"Стадион загружен из {filename}")
            return StadiumAdapter.from_dict(data)
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None


# Расширение класса Stadium методами сериализации
class StadiumWithSerialization(Stadium):
    """Класс Stadium с методами сериализации."""

    def save_to_json_adapter(self, filename: str) -> bool:
        """Сохранение в JSON через адаптер."""
        return StadiumAdapter.save_to_json(self, filename)

    @classmethod
    def load_from_json_adapter(cls, filename: str):
        """Загрузка из JSON через адаптер."""
        return StadiumAdapter.load_from_json(filename)

    def save_to_pickle(self, filename: str) -> bool:
        """Сохранение в Pickle."""
        try:
            with open(filename, 'wb') as f:
                pickle.dump(self, f)
            print(f"Стадион сохранён в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @classmethod
    def load_from_pickle(cls, filename: str):
        """Загрузка из Pickle."""
        try:
            with open(filename, 'rb') as f:
                stadium = pickle.load(f)
            print(f"Стадион загружен из {filename}")
            return stadium
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None


# Демонстрация работы
if __name__ == "__main__":
    print("ЗАДАНИЕ 3: КЛАСС СТАДИОН (JSON через Adapter)")

    # Создаём стадион
    stadium1 = StadiumWithSerialization("Лужники", "Москва", 81000, 1956)
    print(f"\nСоздан: {stadium1}")
    print(stadium1.open_stadium())
    print(stadium1.hold_event("Финал Чемпионата мира по футболу"))

    # Сохранение в JSON через Adapter
    print("\n--- Сохранение в JSON (Adapter) ---")
    stadium1.save_to_json_adapter("stadium.json")

    # Загрузка из JSON через Adapter
    print("\n--- Загрузка из JSON (Adapter) ---")
    stadium2 = StadiumWithSerialization.load_from_json_adapter("stadium.json")
    if stadium2:
        print(f"Загружен: {stadium2}")
        print(stadium2.hold_event("Концерт"))

    # Сохранение в Pickle
    print("\n--- Сохранение в Pickle ---")
    stadium1.save_to_pickle("stadium.pkl")

    # Загрузка из Pickle
    print("\n--- Загрузка из Pickle ---")
    stadium3 = StadiumWithSerialization.load_from_pickle("stadium.pkl")
    if stadium3:
        print(f"Загружен: {stadium3}")