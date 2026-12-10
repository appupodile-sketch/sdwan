def count_vowels(s):
    return sum(1 for char in s if char.lower() in 'aeiou')

text = input("Enter a string: ")

result = count_vowels(text)

print("Number of vowels:", result)