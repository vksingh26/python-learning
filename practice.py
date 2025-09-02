# code demo
# dictionary
# strings
# function
# set
# Raising custom errors and exception handling
# logic building


def analyze_text(text):
    word_count = len(text.split())
    char_count = len(text)
    vowel_count = 0

    vowel = 'aeiouAEIOU'
    for char in text:
        if char in vowel:
            vowel_count += 1

    print('<<<<< Text Analysis >>>>>')
    print(f"total characters:::: {char_count}")
    print(f"total words:::: {word_count}")
    print(f"total Vowels:::: {vowel_count}")

# analyze_text('Vikash singh a software engineer')

try:
    user_text = input("Enter the text you want to analyze : >> ")
    if not user_text.strip():
        raise ValueError('Empty string is not allowed')
    analyze_text(user_text)
except Exception as e:
    print('Error::', e)