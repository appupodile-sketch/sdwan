
def vowel_count(s):
    #count = 0
    #for char in s:
    return sum(1 for char in s if char in "aeiou")

count = vowel_count("appa")
print(count)