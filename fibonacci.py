# Iterative
def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# Recursive with call count
call_count = 0
def fib_recursive(n):
    global call_count
    call_count += 1
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

#user input
n = int(input("Enter a number: "))

print("Iterative Fibonacci =", fib_iterative(n))

call_count = 0
print("Recursive Fibonacci =", fib_recursive(n))
print("Recursive calls =", call_count)