# Recursion
# Lambda function
# Enumerate and its use cases
# if__name == '__main__'
# File operation: read, write, append
# using built-in liberaries
import os

def recursive_reverse(word):
    if len(word) == 0:
        return ''
    return recursive_reverse(word[1:]) + word[0]

def word_stats(word):
    return {
        "length": len(word),
        "first_letter": word[0],
        "last_letter": word[-1],
        "unique_letters": list(set(word))
    }

def save_to_file(filename, data):
    with open(filename, 'a') as f:
        f.write(data + '\n')

def read_file(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            for i, line in enumerate(f, start=1):
                print(f'{i}: {line.strip()}')
    else:
        print('No records found')


def play_game():
    filename = 'word_explorer_records.txt'
    print("<<<<<< Welcome to the word explorer game >>>>>>")

    while True:
       word = input("\n Please enter a word (or type *exit* to quit the game): ").strip()

       if word.lower() == 'exit':
           break
       try:
           if not word.isalpha():
               raise ValueError("Word must contains only alphabets")
           reversed_word = recursive_reverse(word)
           stats = word_stats(word)
           shout = lambda w: w.upper() + '!!!'
           data = f"word: {word}, Reversed Word: {reversed_word}, Stats: {stats}, Shout the word: {shout(word)}"
           print(data)
           save_to_file(filename, data)
       except Exception as e:
           print(f'Error: {e}')
    read_file(filename)

if __name__ == '__main__':
    play_game()
