# word = input("Enter a word: ")
def count_characters(text):
    """
    This function calculates the number of
    characters in a given string.
    """
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts

word = input("Enter a word: ")

print(count_characters(word))

