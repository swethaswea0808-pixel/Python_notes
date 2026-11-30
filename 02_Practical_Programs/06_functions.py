def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True

def factorial(number):
    if number < 0:
        raise ValueError("Use a non-negative integer.")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result

value = int(input("Enter a whole number: "))
print("Prime:", is_prime(value))
print("Factorial:", factorial(value))
