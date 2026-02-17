"""
INTERMEDIATE PYTHON EXERCISES
Complete each function according to its docstring.
Run the file to test your solutions.
"""

# Exercise 1: Recursion
from functools import wraps
from time import time


def fibonacci(n):
    """
    Return the nth Fibonacci number (0-indexed).
    Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, ...

    Example:
        fibonacci(6) -> 8
    """
    a = 0
    b = 1
    if n < 0:
        print("Incorrect input")
    elif n == 0:
        return a
    elif n == 1:
        return b
    else:
        for i in range(1, n):
            c = a + b
            a = b
            b = c
        return b


# Exercise 2: List Manipulation
def remove_duplicates(items):
    """
    Remove duplicates from a list while preserving order.

    Example:
        remove_duplicates([1, 2, 2, 3, 1, 4]) -> [1, 2, 3, 4]
    """
    return list(set(items))


# Exercise 3: Nested Data Structures
def flatten_list(nested_list):
    """
    Flatten a nested list of arbitrary depth.

    Example:
        flatten_list([1, [2, 3], [4, [5, 6]]]) -> [1, 2, 3, 4, 5, 6]
    """
    res = []
    for x in nested_list:
        if isinstance(x, list):
            res.extend(flatten_list(x))
        else:
            res.append(x)
    return res


# Exercise 4: String Algorithms
def is_palindrome(text):
    """
    Check if a string is a palindrome (reads same forwards and backwards).
    Ignore spaces, punctuation, and case.

    Example:
        is_palindrome("A man a plan a canal Panama") -> True
    """
    pal = True
    text = text.replace(" ", "").lower()
    i, j = 0, len(text) - 1
    while i < j:
        if text[i] != text[j]:
            pal = False
            break
        i += 1
        j -= 1
    return pal


# Exercise 5: Classes and OOP
class BankAccount:
    """
    Create a BankAccount class with:
    - __init__(self, owner, balance=0)
    - deposit(self, amount) - add to balance
    - withdraw(self, amount) - subtract from balance if sufficient funds
    - get_balance(self) - return current balance
    """

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount

    def get_balance(self):
        return self.balance


# Exercise 6: Decorators
def timing_decorator(func):
    """
    Create a decorator that prints how long a function takes to execute.
    Use the time module.

    Example output:
        Function 'my_func' took 0.0023 seconds
    """

    @wraps(func)
    def wrapper():
        time_start = time()
        result = func()
        time_end = time()
        time_duration = time_end - time_start

        print(f"Function '{func.__name__}' took {time_duration:.3f} seconds")
        return result

    return wrapper


# Exercise 7: Generator
def prime_generator(limit):
    """
    Create a generator that yields prime numbers up to the limit.

    Example:
        list(prime_generator(10)) -> [2, 3, 5, 7]
    """
    primes = []
    is_prime = True
    for candidate in range(limit):
        if candidate <= 1:
            continue
        is_prime = True
        for i in range(2, candidate - 1):
            if candidate % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
    return primes


# Exercise 8: Lambda and Functional Programming
def sort_by_second_element(tuples_list):
    """
    Sort a list of tuples by their second element using lambda.

    Example:
        sort_by_second_element([(1, 3), (2, 1), (3, 2)]) -> [(2, 1), (3, 2), (1, 3)]
    """
    res = sorted(tuples_list, key=lambda x: x[1])
    return res


# Tests
if __name__ == "__main__":
    print("Testing Intermediate Exercises...")
    print("-" * 40)

    # Test 1
    print("Test 1: Fibonacci")
    result = fibonacci(6)
    print(f"  fibonacci(6) = {result}")
    print(f"  Expected: 8 | Pass: {result == 8}\n")

    # Test 2
    print("Test 2: Remove Duplicates")
    result = remove_duplicates([1, 2, 2, 3, 1, 4])
    print(f"  remove_duplicates([1, 2, 2, 3, 1, 4]) = {result}")
    print(f"  Expected: [1, 2, 3, 4] | Pass: {result == [1, 2, 3, 4]}\n")

    # Test 3
    print("Test 3: Flatten List")
    result = flatten_list([1, [2, 3], [4, [5, 6]]])
    print(f"  flatten_list([1, [2, 3], [4, [5, 6]]]) = {result}")
    print(f"  Expected: [1, 2, 3, 4, 5, 6] | Pass: {result == [1, 2, 3, 4, 5, 6]}\n")

    # Test 4
    print("Test 4: Is Palindrome")
    result = is_palindrome("A man a plan a canal Panama")
    print(f"  is_palindrome('A man a plan a canal Panama') = {result}")
    print(f"  Expected: True | Pass: {result == True}\n")

    # Test 5
    print("Test 5: BankAccount Class")
    try:
        account = BankAccount("John Doe", 100)
        account.deposit(50)
        account.withdraw(30)
        balance = account.get_balance()
        print(f"  Final balance: {balance}")
        print(f"  Expected: 120 | Pass: {balance == 120}\n")
    except Exception as e:
        print(f"  Error: {e}\n")

    # Test 6
    print("Test 6: Timing Decorator")
    print("  (Check if function prints timing information)")
    try:

        @timing_decorator
        def sample_func():
            return sum(range(1000))

        sample_func()
        print()
    except Exception as e:
        print(f"  Error: {e}\n")

    # Test 7
    print("Test 7: Prime Generator")
    result = list(prime_generator(10))
    print(f"  list(prime_generator(10)) = {result}")
    print(f"  Expected: [2, 3, 5, 7] | Pass: {result == [2, 3, 5, 7]}\n")

    # Test 8
    print("Test 8: Sort by Second Element")
    result = sort_by_second_element([(1, 3), (2, 1), (3, 2)])
    print(f"  sort_by_second_element([(1, 3), (2, 1), (3, 2)]) = {result}")
    print(
        f"  Expected: [(2, 1), (3, 2), (1, 3)] | Pass: {result == [(2, 1), (3, 2), (1, 3)]}\n"
    )
