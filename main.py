import sys
from stats import get_word_count, get_char_count, print_results

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file = sys.argv[1]
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file}...")
    print_results(get_word_count(get_book_text(file)), get_char_count(get_book_text(file)))


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read();
    return file_contents


main()