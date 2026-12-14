

def remove_duplicates(numbers):
    return list(set(numbers))

numbers = input("Enter numbers")

n = remove_duplicates(numbers)
print(n)


"""def remove_duplicates(lst):
    return list(set(lst))

numbers = input ("Enter a list: ")

n = remove_duplicates(numbers)
print(n)"""