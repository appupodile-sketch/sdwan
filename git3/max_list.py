
def find_max_element(lst):
    if not lst:  # If the list is empty
        return None  # Return None since there is no maximum element
    max_element = lst[0]  # Initialize max_element with the first element of the list
    for num in lst:
        if num > max_element:
            max_element = num
    return max_element

# Example usage
my_list = [10, 23, 45, 67, 12, 89, 34]
max_element = find_max_element(my_list)
print("Maximum element in the list:", max_element)


"""
num = input ("enter the number")
def max_number(number):
    return max(number)

n = max_number(num)
print(n)
"""