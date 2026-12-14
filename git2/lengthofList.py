
def list_length(numbers):
    count = 0
    for number in numbers:
        count +=1
    return count
numbers = input("Enter the numbers")

l = list_length(numbers)
print(l)