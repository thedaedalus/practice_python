"""
ADVANCED PYTHON EXERCISES
Complete each function according to its docstring.
Run the file to test your solutions.
"""

import asyncio
import re
from collections import OrderedDict, deque
from typing import Any, Dict, Hashable, List, Optional, Self, TypeVar


# Exercise 1: Context Manager
class FileLogger:
    """
    Create a context manager that logs to a file.

    Requirements:
    - __init__(self, filename): Store the filename
    - __enter__(self): Open the file for writing, return self
    - __exit__(self, exc_type, exc_val, exc_tb): Close the file
    - write_log(self, message): Write message to the file with a newline

    Usage:
        with FileLogger('log.txt') as logger:
            logger.write_log('message')
    """

    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, "w")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        return False

    def write_log(self, message):
        self.file.write(message + "\n")


# Exercise 2: Metaclasses
class SingletonMeta(type):
    """
    Create a metaclass that implements the Singleton pattern.
    Only one instance of a class using this metaclass should exist.

    IMPORTANT:
    - __new__ and __init__ control CLASS creation (when you define the class)
    - __call__ controls INSTANCE creation (when you call MyClass())

    For Singleton, you need to control INSTANCE creation, so use __call__.

    Implementation hints:
    1. Create a class attribute _instances = {} to store instances
    2. Override __call__(cls, *args, **kwargs)
    3. Check if cls is in _instances
    4. If not, create instance with super().__call__(*args, **kwargs)
    5. Return the instance from _instances

    See metaclass_examples.py for detailed explanation!
    """

    _instance = None

    def __call__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__call__(*args, **kwargs)
        return cls._instance


# Exercise 3: Async/Await


async def fetch_data_async(url: str) -> str:
    """
    Simulate an async data fetch.
    Use asyncio.sleep to simulate network delay.
    Return a message with the URL.
    """
    asyncio.sleep(2)
    return url


# Exercise 4: Data Structure - LRU Cache
class LRUCache:
    """
    Implement a Least Recently Used (LRU) cache.

    Methods:
    - __init__(self, capacity: int)
    - get(self, key: int) -> int  (return -1 if not found)
    - put(self, key: int, value: int) -> None

    When capacity is exceeded, remove least recently used item.
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            if len(self.cache) == self.capacity:
                self.cache.popitem(last=False)
            self.cache[key] = value
        else:
            self.cache.move_to_end(key)
            self.cache[key] = value


# Exercise 5: Algorithm - Binary Search
def binary_search(sorted_list: List[int], target: int) -> int:
    """
    Implement binary search to find the index of target.
    Return -1 if not found.

    Example:
        binary_search([1, 3, 5, 7, 9], 5) -> 2
    """
    low = 0
    high = len(sorted_list) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if sorted_list[mid] < target:
            low = mid + 1
        elif sorted_list[mid] > target:
            high = mid - 1
        else:
            return mid
    return -1


# Exercise 6: Graph Algorithm - BFS
def bfs_shortest_path(
    graph: Dict[str, List[str]], start: str, end: str
) -> Optional[List[str]]:
    """
    Find shortest path between start and end using Breadth-First Search.
    Return the path as a list, or None if no path exists.

    Example:
        graph = {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F'],
            'D': [],
            'E': ['F'],
            'F': []
        }
        bfs_shortest_path(graph, 'A', 'F') -> ['A', 'C', 'F']
    """
    queue = deque([(0, [start])])
    visited = set([start])
    min_distances = {start: 0}
    while queue:
        distance, path = queue.popleft()
        node = path[-1]
        min_distances[node] = distance
        if node == end:
            return path
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((distance + 1, path + [neighbour]))
    return None


# Exercise 7: Dynamic Programming
def longest_common_subsequence(text1: str, text2: str) -> int:
    """
    Find the length of the longest common subsequence.
    Use dynamic programming.

    Example:
        longest_common_subsequence("abcde", "ace") -> 3
    """
    m = len(text1)
    n = len(text2)
    dp = [[0] * (n + 1) for x in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


# Exercise 8: Regular Expressions
def extract_emails(text: str) -> List[str]:
    """
    Extract all email addresses from text using regex.

    Example:
        extract_emails("Contact: john@example.com or jane@test.org")
        -> ['john@example.com', 'jane@test.org']
    """
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,3}"
    emails = re.findall(pattern, text)
    return emails


# Tests
if __name__ == "__main__":
    print("Testing Advanced Exercises...")
    print("-" * 40)

    # Test 1
    print("Test 1: Context Manager")
    print("  (Check if FileLogger works as context manager)")
    try:
        import os

        test_file = "test_log.txt"
        with FileLogger(test_file) as logger:
            logger.write_log("Test message")
            logger.write_log("Another message")

        # Check if file was created and has content
        if os.path.exists(test_file):
            with open(test_file, "r") as f:
                content = f.read()
            print(f"  File created: True")
            print(f"  Content written: {len(content) > 0}")
            os.remove(test_file)  # Clean up
            print(f"  Pass: {len(content) > 0}\n")
        else:
            print(f"  File created: False")
            print(f"  Pass: False\n")
    except Exception as e:
        print(f"  Error: {e}\n")

    # Test 2
    print("Test 2: Singleton Metaclass")
    print("  (Check if only one instance is created)")
    try:

        class MyClass(metaclass=SingletonMeta):
            pass

        obj1 = MyClass()
        obj2 = MyClass()
        print(f"  obj1 is obj2: {obj1 is obj2}")
        print(f"  Expected: True | Pass: {obj1 is obj2}\n")
    except Exception as e:
        print(f"  Error: {e}\n")

    # Test 3
    print("Test 3: Async Function")
    print("  (Requires asyncio.run to test)")
    print("  Manual test: asyncio.run(fetch_data_async('http://example.com'))\n")

    # Test 4
    print("Test 4: LRU Cache")
    try:
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        result1 = cache.get(1)
        cache.put(3, 3)  # evicts key 2
        result2 = cache.get(2)
        print(f"  get(1): {result1}, get(2): {result2}")
        print(f"  Expected: 1, -1 | Pass: {result1 == 1 and result2 == -1}\n")
    except Exception as e:
        print(f"  Error: {e}\n")

    # Test 5
    print("Test 5: Binary Search")
    result = binary_search([1, 3, 5, 7, 9], 5)
    print(f"  binary_search([1, 3, 5, 7, 9], 5) = {result}")
    print(f"  Expected: 2 | Pass: {result == 2}\n")

    # Test 6
    print("Test 6: BFS Shortest Path")
    graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": ["F"], "F": []}
    result = bfs_shortest_path(graph, "A", "F")
    print(f"  bfs_shortest_path(graph, 'A', 'F') = {result}")
    print(f"  Expected: ['A', 'C', 'F'] | Pass: {result == ['A', 'C', 'F']}\n")

    # Test 7
    print("Test 7: Longest Common Subsequence")
    result = longest_common_subsequence("abcde", "ace")
    print(f"  longest_common_subsequence('abcde', 'ace') = {result}")
    print(f"  Expected: 3 | Pass: {result == 3}\n")

    # Test 8
    print("Test 8: Extract Emails")
    result = extract_emails("Contact: john@example.com or jane@test.org")
    print(f"  extract_emails('Contact: john@example.com or jane@test.org') = {result}")
    print(f"  Expected: ['john@example.com', 'jane@test.org']")
    print(f"  Pass: {result == ['john@example.com', 'jane@test.org']}\n")
