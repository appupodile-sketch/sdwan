
"""
num = input("enter the number")

temp = num

power = len(str(num))
total = 0

while temp > 0 :
    digit = temp % 10
    total = total + digit ** power
    temp = temp // 10

if total == num:
    print ("Armstrong number")
else:
    print ("not an Armstrong number")





"""

num = int(input("Enter a number: "))

temp = num
power = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** power
    temp = temp // 10

if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")


"""
def is_armstrong(number):
    # Convert number to string to get its length
    num_str = str(number)
    # Get the number of digits
    num_digits = len(num_str)
    # Initialize sum
    armstrong_sum = 0
    # Calculate the sum of digits raised to the power of the number of digits
    for digit in num_str:
        armstrong_sum += int(digit) ** num_digits
    # Check if the sum is equal to the original number
    return armstrong_sum == number

# Example usage
input_number = 153
if is_armstrong(input_number):
    print(input_number, "is an Armstrong number.")
else:
    print(input_number, "is not an Armstrong number.")
    
"""