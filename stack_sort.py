class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def display(self):
        return self.stack

# Selection Sort function
def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst

# Create stack
s = Stack()

# Take input from user
elements = list(map(int, input("Enter stack elements separated by space: ").split()))

# Push elements into stack
for item in elements:
    s.push(item)

print("Stack elements:", s.display())

# Convert to list and sort
sorted_stack = selection_sort(s.display())

print("Sorted elements:", sorted_stack)