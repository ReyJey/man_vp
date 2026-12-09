"""
Single Responsibility Principle
One job to do / One reason to be changed
"""
import json


# Corect
class BookPage:

    def __init__(self, title: str, number: int) -> None:
        self.__title: str = title
        self.__number: int = number

    def get_book_page(self) -> dict:
        return {"title": self.__title, "number": self.__number}


class BookPageFormatter:

    @staticmethod
    def format_json(book_page: BookPage) -> str:
        return json.dumps(book_page.get_book_page())


if __name__ == "__main__":
    page = BookPage("Lord of the Rings", 2)
    print(BookPageFormatter.format_json(page))


# Not corect
# Проблема, що форматування даних в одному класі з іншим фкункціоналом буде багато для одного класу.
#
# class BookPage:
#     def __init__(self, title: str, number: int) -> None:
#         self.__title: str = title
#         self.__number: int = number

#     def get_book_page(self) -> dict:
#         return {"title": self.__title, "number": self.__number}

#     def format_json(self) -> str:
#         return json.dumps(self.get_book_page())


# if __name__ == "__main__":
#     page = BookPage("Lord of the Rings", 2)
#     print(page.format_json())
