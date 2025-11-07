import sys

from stats import get_book_letters, get_book_words, sort_book_letters

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book_path = sys.argv[1]


def get_book_text(filepath: str):
    with open(filepath) as f:
        return f.read()


def main():
    book_text = get_book_text(book_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    num_words = get_book_words(book_text)
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    book_letters = get_book_letters(book_text)
    sorted_book_letters_count = sort_book_letters(book_letters)
    for letter in sorted_book_letters_count:
        print(f"{letter['char']}: {letter['num']}")
    print("============= END ===============")


main()
