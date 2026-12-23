
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 7
for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        sum = numbers[i] + numbers[j]
        if sum == target:
            print(numbers[i], numbers[j])