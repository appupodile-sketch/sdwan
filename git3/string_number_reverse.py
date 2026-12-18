

def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

# Example usage
input_string = "Hello"
reversed_string = reverse_string(input_string)
print("Original string:", input_string)
print("Reversed string:", reversed_string)



"""
num = 1234
rev =0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10
print(rev)


string = "appa"
str_rev = string[::-1]
print(str_rev)
"""