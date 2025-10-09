from stats import number_words
from stats import character_count
from stats import sort_dictionary
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    text = get_book_text(book_path)
    character_dictionary = character_count(text)
    list_of_words = sort_dictionary(character_dictionary)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {number_words(text)} total words")
    print("--------- Character Count -------")
    for item in list_of_words:
        ch = item["char"]
        if ch.isalpha():  # skip non-letters
            print(f"{ch}: {item['num']}")
    print("============= END ===============")


def get_book_text(book_path):
    with open(book_path) as f:
        return f.read()


main()