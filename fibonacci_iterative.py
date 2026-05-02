#Iterative Fibonacci, using loops to keep the value updating

n = int(input("Enter number of terms: "))

a = 0
b = 1

print(f"Fibonacci Sequence of {n} terms:")

for i in range(n):
    print(a, end= " ")
    a, b = b, a + b
    