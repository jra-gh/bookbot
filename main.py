import sys
from mimetypes import knownfiles

from stats import get_char_count, get_number_words, sort_char_counts


def get_book_text(path):
    file_contents = None
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_number_words(book_text)
    char_counts = get_char_count(book_text)
    sorted_char_counts = sort_char_counts(char_counts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char_count in sorted_char_counts:
        if char_count["char"].isalpha():
            print(f"{char_count['char']}: {char_count['num']}")
    print("============= END ===============")


main()
