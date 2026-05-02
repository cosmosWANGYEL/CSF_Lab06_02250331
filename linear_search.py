def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i + 1   # position (1-based)
    return -1

# Taking list input from user
lst = list(map(int, input("Enter list elements separated by space: ").split()))

# Taking element to search
x = int(input("Enter element to search: "))

result = linear_search(lst, x)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")