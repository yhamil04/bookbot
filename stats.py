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