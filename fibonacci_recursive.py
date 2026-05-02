# Recursive Fibonacci, using function calls

def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)

terms = int(input("Enter number of terms: "))

print(f"Fibonacci Sequence of {terms} terms:")

for i in range(terms):
    print(fib(i), end=" ")

