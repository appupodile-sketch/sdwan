

def remove_duplicates(lst):
    return list(set(lst))

numbers = input ("Enter a list: ")

n = remove_duplicates(numbers)
print(n)