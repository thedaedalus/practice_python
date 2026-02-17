"""
BEGINNER PYTHON EXERCISES
Complete each function according to its docstring.
Run the file to test your solutions.
"""


# Exercise 1: String Manipulation
def reverse_string(text):
    """
    Return the reversed version of the input string.

    Example:
        reverse_string("hello") -> "olleh"
    """
    return text[::-1]


# Exercise 2: Lists
def find_max(numbers):
    """
    Find and return the maximum number in a list.
    Don't use the built-in max() function.

    Example:
        find_max([3, 7, 2, 9, 1]) -> 9
    """
    max = 0
    for i in range(len(numbers)):
        if numbers[i] > max:
            max = numbers[i]
    return max


# Exercise 3: Conditionals
def grade_calculator(score):
    """
    Return a letter grade based on the score:
    90-100: 'A'
    80-89: 'B'
    70-79: 'C'
    60-69: 'D'
    Below 60: 'F'

    Example:
        grade_calculator(85) -> 'B'
    """
    if score >= 90 and score <= 100:
        return "A"
    elif score >= 80 and score <= 89:
        return "B"
    elif score >= 70 and score <= 79:
        return "C"
    elif score >= 60 and score <= 69:
        return "D"
    else:
        return "F"


# Exercise 4: Loops
def count_vowels(text):
    """
    Count and return the number of vowels (a, e, i, o, u) in the text.
    Case insensitive.

    Example:
        count_vowels("Hello World") -> 3
    """
    count = 0
    for letter in text.lower():
        if (
            letter == "a"
            or letter == "e"
            or letter == "i"
            or letter == "o"
            or letter == "u"
        ):
            count += 1
    return count


# Exercise 5: List Comprehension
def squares_of_evens(numbers):
    """
    Return a list containing the squares of only the even numbers.

    Example:
        squares_of_evens([1, 2, 3, 4, 5]) -> [4, 16]
    """
    squares = []
    for num in numbers:
        if num % 2 == 0:
            num *= num
            squares.append(num)
    return squares


# Exercise 6: Dictionary
def word_frequency(text):
    """
    Return a dictionary with word frequencies.
    Convert to lowercase and split by spaces.

    Example:
        word_frequency("hello world hello") -> {'hello': 2, 'world': 1}
    """
    word_frequency = {}
    words = text.split(" ")
    for word in words:
        if word not in word_frequency:
            word_frequency[word] = 1
        else:
            word_frequency[word] = word_frequency[word] + 1
    return word_frequency


# Tests
if __name__ == "__main__":
    print("Testing Beginner Exercises...")
    print("-" * 40)

    # Test 1
    print("Test 1: Reverse String")
    result = reverse_string("hello")
    print(f"  reverse_string('hello') = {result}")
    print(f"  Expected: 'olleh' | Pass: {result == 'olleh'}\n")

    # Test 2
    print("Test 2: Find Max")
    result = find_max([3, 7, 2, 9, 1])
    print(f"  find_max([3, 7, 2, 9, 1]) = {result}")
    print(f"  Expected: 9 | Pass: {result == 9}\n")

    # Test 3
    print("Test 3: Grade Calculator")
    result = grade_calculator(85)
    print(f"  grade_calculator(85) = {result}")
    print(f"  Expected: 'B' | Pass: {result == 'B'}\n")

    # Test 4
    print("Test 4: Count Vowels")
    result = count_vowels("Hello World")
    print(f"  count_vowels('Hello World') = {result}")
    print(f"  Expected: 3 | Pass: {result == 3}\n")

    # Test 5
    print("Test 5: Squares of Evens")
    result = squares_of_evens([1, 2, 3, 4, 5])
    print(f"  squares_of_evens([1, 2, 3, 4, 5]) = {result}")
    print(f"  Expected: [4, 16] | Pass: {result == [4, 16]}\n")

    # Test 6
    print("Test 6: Word Frequency")
    result = word_frequency("hello world hello")
    print(f"  word_frequency('hello world hello') = {result}")
    print(
        f"  Expected: {{'hello': 2, 'world': 1}} | Pass: {result == {'hello': 2, 'world': 1}}\n"
    )
