num = 1234
rev =0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10
print(rev)


"""string = "appa"
str_rev = string[::-1]
print(str_rev)
"""