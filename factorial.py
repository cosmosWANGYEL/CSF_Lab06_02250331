# Factorial calculation using both iterative and recursive approaches
def factorial_iterative(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n-1)

#taking user input
n = int(input("Enter number: "))

print("Iterative factorial =", factorial_iterative(n))
print("Recursive factorial =", factorial_recursive(n))