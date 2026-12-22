
list = [1,2,3,4,5,6,7,9,0, -1]

def find_min(list):
    min = list[0]
    for num in list:

        if num < min:
           min = num
    return min

print(find_min(list))


