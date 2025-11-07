from typing import TypedDict


def get_book_words(book: str):
    return len(book.split())


class CharCount(TypedDict):
    char: str
    num: int


def get_book_letters(book: str) -> list[CharCount]:
    letter_counts = []
    book_lower = book.lower()

    for char in set(book_lower):
        if char.isalpha():
            letter_counts.append({"char": char, "num": book_lower.count(char)})

    return letter_counts


def sort_book_letters(letters: list[CharCount]):
    def sort_on(items):
        return items["num"]

    letters.sort(reverse=True, key=sort_on)

    return letters
