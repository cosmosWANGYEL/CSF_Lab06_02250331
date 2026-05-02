def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst

# Taking input from user
lst = list(map(int, input("Enter list elements separated by space: ").split()))

print("Original List:", lst)

sorted_list = selection_sort(lst)

print("Sorted List:", sorted_list)