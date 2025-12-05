from stats import count_words, character_count, sorted_characters_num
import sys 

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]

    book = get_book_text(book_path)
    num_words = count_words(book)
    num_characters = character_count(book)
    sorted_characters = sorted_characters_num(num_characters)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char_dict in sorted_characters: 
        ch = char_dict["char"]
        if ch.isalpha():
            print(f"{ch}: {char_dict['num']}")
    print("============= END ===============")
    
if __name__ == "__main__":
    main()