import math

def indexed_search(arr, target):
    n = len(arr)
    block_size = int(math.sqrt(n))
    
    start = 0
    end = block_size

    # Finding the block
    while start < n and arr[min(end, n) - 1] < target:
        start = end
        end += block_size
        if start >= n:
            return -1

    # Linear search within block
    for i in range(start, min(end, n)):
        if arr[i] == target:
            return i + 1   # position (1-based)

    return -1

# Taking sorted list input
arr = list(map(int, input("Enter sorted list elements separated by space: ").split()))

# Taking element to search
x = int(input("Enter element: "))

result = indexed_search(arr, x)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")