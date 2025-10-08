from stats import number_words
from stats import character_count

def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    character_dictionary = character_count(text)
    print(f"Found {number_words(text)} total words")
    print(character_dictionary)

def get_book_text(book_path):
    with open(book_path) as f:
        return f.read()


main()