def get_word_count(str):
    return f"Found {len(str.split())} total words"


def get_char_count(str):
    letters = {}
    for letter in str.lower():
        if letter in letters:
            letters[letter] += 1
        else:
            letters[letter] = 1
    return letters


def print_results(wordCount, letters):
    print("----------- Word Count ----------")
    print(wordCount)
    print("--------- Character Count -------")
    for letter, count in sorted(list(letters.items()), key=sort_on, reverse=True):
        if letter.isalpha():
            print(f"{letter}: {count}")
    print("============= END ===============")

def sort_on(items):
    return items[1]