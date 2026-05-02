class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def display(self):
        return self.queue

# Linear Search function
def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i + 1   # position (1-based)
    return -1

# Create queue
q = Queue()

# Take input from user
elements = list(map(int, input("Enter queue elements separated by space: ").split()))

# Insert elements into queue
for item in elements:
    q.enqueue(item)

print("Queue elements:", q.display())

# Search element
x = int(input("Enter element to search: "))

result = linear_search(q.display(), x)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")