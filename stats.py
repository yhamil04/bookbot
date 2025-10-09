def number_words(text):
    words = text.split()
    return len(words)

def character_count(words):
    char_counts = {}
    characters = words.lower()
    for character in characters:
        if character in char_counts:
            char_counts[character] += 1
        else:
            char_counts[character] = 1
    return char_counts

def sort_dictionary(char_counts):
    sorted_list = []

    for character in char_counts:
        sorted_list.append({"char": character, "num": char_counts[character]})

    def sort_on(dict_item):
        return dict_item["num"]

    sorted_list.sort(key=sort_on, reverse=True)
    return sorted_list



