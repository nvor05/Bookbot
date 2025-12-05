    
def count_words(text):
    words = text.split()
    return len(words)

def character_count(text):
    characters_num = {}
    book_text = text.lower()
    for i in book_text:
        if i in characters_num:
            characters_num[i] += 1
        else:
            characters_num[i] = 1
    return characters_num

def sort_on(items):
    return items["num"]

def sorted_characters_num(unsorted_characters_num):
    sorted_dicts_of_characters = []
    for ch in unsorted_characters_num: 
        sorted_dicts_of_characters.append({"char": ch, "num": unsorted_characters_num[ch]})
    sorted_dicts_of_characters.sort(reverse=True, key=sort_on)
    return sorted_dicts_of_characters 