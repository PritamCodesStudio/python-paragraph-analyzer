print(f"=============Paragrapgh Analyzer=================\n")

paragraph=input("Write your Paragraph Here: ")

#Total Numbers Of Character:
character=len(paragraph)

#Total Numbers Of Words:
words=len(paragraph.split())

#Total Numbers Of Vowels:
vowels=0
for i in paragraph.lower():
    if i in "aeiou":
        vowels+=1

#Total Numbers Of Consonants:
consonants=0
for j in paragraph.lower():
    if j.isalpha() and j not in "aeiou":
        consonants+=1

#Total Numbers Of Digits:
digits=0
for k in paragraph:
    if k.isdigit():
        digits+=1

#Total Numbers of Spaces and Special Characters:
spaces=0
special_char=0
for l in paragraph:
    if l.isspace():
        spaces+=1
    elif not l.isalnum():
        special_char+=1

#Total Number Of Sentences:
sentence=0
for m in paragraph:
    if m in "!?.":
        sentence+=1

#Average Length Of Word In Paragraph
total_length=0
for n in paragraph.split():
    total_length+=len(n)

average_length= total_length/len(paragraph)

#Longest Word In the Paragrapgh:
longest_word=max(paragraph.split(),key=len)

#Shortest Word In the Paragrapgh:
shortest_word=min(paragraph.split(),key=len)

#Paragrapgh in UPPERCASE:
uppercase_paragraph=paragraph.upper()

#Paragrapgh in lowercase:
lowercase_paragraph=paragraph.lower()

print(f"=========== Your Paragraph Details ============\n")

print(f"Original Paragraph: {paragraph}\n")
print(f"\nNumber of Charcaters in the Paragraph: {character} charcter(s)\n")
print(f"Number of Words in the Paragraph: {words} word(s)\n")
print(f"Average Length Of Words in the Paragraph: {average_length} word(s)\n")
print(f"Longest Words in the Paragraph: {longest_word}\n")
print(f"Shortest Words in the Paragraph: {shortest_word}\n")
print(f"Number of Sentences in the Paragraph: {sentence} sentence(s)\n")
print(f"Number of Vowels in the Paragraph: {vowels} vowel(s)\n")
print(f"Number of Consonants in the Paragraph: {consonants} consonant(s)\n")
print(f"Number of Digits in the Paragraph: {digits} digit(s)\n")
print(f"Number of Spaces in the Paragraph: {spaces} space(s)\n")
print(f"Number of Special Characters in the Paragraph: {special_char} special character(s)\n")
print(f"Your Paragraph in UPPERCASE: {uppercase_paragraph}\n")
print(f"Your Paragraph in lowercase: {lowercase_paragraph}\n")


print(f"==================================================")

