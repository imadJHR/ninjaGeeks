#exercices 1 
"true"
"true"
"false"
"false"
"true"
"false"
 
x = (1 == True)
y = (1 == False)
a = True + 4
b = False + 10
print("x is", x)
print("y is", y)
print("a:", a)
print("b:", b)




#exercices 2

longest_sentence = ""

print("Let's play a game! Enter the longest sentence you can without the letter 'a'.")
print("Type 'quit' to exit the game.")

while True:

    user_sentence = input("\nEnter a sentence: ")

   
    if user_sentence.lower() == 'quit':
        print("Thanks for playing!")
        break

    if 'a' in user_sentence.lower():
        print("Oh no! Your sentence contains the letter 'a'. Please try again. 😢")
        continue 

   
    if len(user_sentence) > len(longest_sentence):
        longest_sentence = user_sentence
        print(f"\n🎉 Congratulations! You've set a new record!")
        print(f"The new longest sentence has {len(longest_sentence)} characters.")
    else:
        print(f"Good try, but not a new record. The current record is {len(longest_sentence)} characters long. Keep trying! 👍")



#exercices 3  
import string
paragraph = """The quick brown fox jumps over the lazy dog. 
This sentence is a classic pangram, meaning it uses every letter of the English alphabet. 
Isn't that neat? The purpose is to test typefaces and keyboards."""


total_chars = len(paragraph)
sentence_count = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

translator = str.maketrans('', '', string.punctuation)
cleaned_text = paragraph.translate(translator)
words = cleaned_text.split()
word_count = len(words)
lower_words = [word.lower() for word in words]
unique_words = set(lower_words)
unique_word_count = len(unique_words)

non_whitespace_chars = len(paragraph.replace(" ", "").replace("\n", ""))

avg_words_per_sentence = word_count / sentence_count if sentence_count > 0 else 0

non_unique_word_count = word_count - unique_word_count


print("--- 📜 Paragraph Analysis 📜 ---")
print(f"Original Paragraph:\n\"{paragraph}\"\n")
print("--- 📊 Statistics 📊 ---")
print(f"Total characters (including spaces): {total_chars}")
print(f"Sentence count: {sentence_count}")
print(f"Word count: {word_count}")
print(f"Unique word count: {unique_word_count}")
print("\n--- ✨ Bonus Stats ✨ ---")
print(f"Non-whitespace characters: {non_whitespace_chars}")
print(f"Average words per sentence: {avg_words_per_sentence:.2f}")
print(f"Repeated words (non-unique count): {non_unique_word_count}")
print("--------------------------")



