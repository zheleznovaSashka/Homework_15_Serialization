"""
Задание 2: Класс «Книга» с упаковкой/распаковкой.
Для JSON используется JSONEncoder и JSONDecoder.
"""

import json
import pickle


class Book:
    """
    Класс Книга.

    Атрибуты:
        title (str): Название книги
        author (str): Автор книги
        year (int): Год издания
        pages (int): Количество страниц

    Методы:
        open_book(): Открыть книгу
        read_page(): Прочитать страницу
    """

    def __init__(self, title: str, author: str, year: int, pages: int):
        """
        Инициализация книги.

        Args:
            title: Название книги
            author: Автор книги
            year: Год издания
            pages: Количество страниц
        """
        self.title = title
        self.author = author
        self.year = year
        self.pages = pages
        self.current_page = 0

    def open_book(self) -> str:
        """Открыть книгу."""
        self.current_page = 1
        return f"Книга '{self.title}' открыта на странице {self.current_page}"

    def read_page(self) -> str:
        """
        Прочитать текущую страницу и перейти на следующую.

        Returns:
            str: Сообщение о прочитанной странице
        """
        if self.current_page == 0:
            return "Сначала откройте книгу!"

        if self.current_page > self.pages:
            return "Вы закончили книгу!"

        result = f"Читаю страницу {self.current_page} из {self.pages}"
        self.current_page += 1
        return result

    def __str__(self) -> str:
        return f"'{self.title}' - {self.author} ({self.year} г.) - {self.pages} стр."



class BookEncoder(json.JSONEncoder):
    """JSONEncoder для класса Book."""

    def default(self, obj):
        if isinstance(obj, Book):
            return {
                "__class__": "Book",
                "title": obj.title,
                "author": obj.author,
                "year": obj.year,
                "pages": obj.pages,
                "current_page": obj.current_page
            }
        return super().default(obj)


def book_decoder(dct):
    """Decoder для восстановления объекта Book из JSON."""
    if "__class__" in dct and dct["__class__"] == "Book":
        book = Book(dct["title"], dct["author"], dct["year"], dct["pages"])
        book.current_page = dct.get("current_page", 0)
        return book
    return dct


# Расширение класса Book методами сериализации
class BookWithSerialization(Book):
    """Класс Book с методами сериализации."""

    def save_to_json(self, filename: str) -> bool:
        """
        Сохранение в JSON с использованием Encoder.

        Args:
            filename: Имя файла
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self, f, cls=BookEncoder, ensure_ascii=False, indent=4)
            print(f"Книга сохранена в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @classmethod
    def load_from_json(cls, filename: str):
        """
        Загрузка из JSON с использованием Decoder.

        Args:
            filename: Имя файла
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f, object_hook=book_decoder)
            print(f"Книга загружена из {filename}")
            return data
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None

    def save_to_pickle(self, filename: str) -> bool:
        """Сохранение в Pickle."""
        try:
            with open(filename, 'wb') as f:
                pickle.dump(self, f)
            print(f"Книга сохранена в {filename}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False

    @classmethod
    def load_from_pickle(cls, filename: str):
        """Загрузка из Pickle."""
        try:
            with open(filename, 'rb') as f:
                book = pickle.load(f)
            print(f"Книга загружена из {filename}")
            return book
        except FileNotFoundError:
            print(f"Файл {filename} не найден!")
            return None
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return None


# Демонстрация работы
if __name__ == "__main__":
    print("ЗАДАНИЕ 2: КЛАСС КНИГА (JSON через Encoder)")


    # Создаём книгу
    book1 = BookWithSerialization("Война и мир", "Лев Толстой", 1869, 1300)
    print(f"\nСоздана: {book1}")
    print(book1.open_book())
    print(book1.read_page())
    print(book1.read_page())

    # Сохранение в JSON через Encoder
    print("\n--- Сохранение в JSON (Encoder) ---")
    book1.save_to_json("book.json")

    # Загрузка из JSON через Decoder
    print("\n--- Загрузка из JSON (Decoder) ---")
    book2 = BookWithSerialization.load_from_json("book.json")
    if book2:
        print(f"Загружена: {book2}")
        print(book2.read_page())

    # Сохранение в Pickle
    print("\n--- Сохранение в Pickle ---")
    book1.save_to_pickle("book.pkl")

    # Загрузка из Pickle
    print("\n--- Загрузка из Pickle ---")
    book3 = BookWithSerialization.load_from_pickle("book.pkl")
    if book3:
        print(f"Загружена: {book3}")