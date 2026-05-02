def selection_sort_trace(lst):
    n = len(lst)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        
        # Swap
        lst[i], lst[min_index] = lst[min_index], lst[i]
        
        # Print after each pass
        print(f"Pass {i+1}: {lst}")

# Taking input from user
lst = list(map(int, input("Enter list elements separated by space: ").split()))

selection_sort_trace(lst)