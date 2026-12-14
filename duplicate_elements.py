



"""def find_duplicates(list):
    seen = set()
    duplicates = set()

    for item in list :
        if item in seen :
            duplicates.add(item)
        else :
            seen.add(item)
    return list(duplicates)

list = input("enter the list")
duplicated = find_duplicates(list)

print(duplicated)
