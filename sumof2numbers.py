numbers = [2, 4, 3, 5, 1, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == 7 :
            print(numbers [i], numbers[j])


