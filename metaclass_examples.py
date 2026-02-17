"""
METACLASS EXAMPLES - Understanding the difference
"""

# ==========================================
# Example 1: Basic Metaclass Structure
# ==========================================
print("=" * 50)
print("Example 1: Basic Metaclass with __new__")
print("=" * 50)


class BasicMeta(type):
    """
    This is what resources show for CREATING a metaclass.
    __new__ controls how the CLASS itself is created.
    """

    def __new__(mcs, name, bases, namespace):
        print(f"Creating class: {name}")
        # You can modify the class here before it's created
        namespace["added_by_metaclass"] = True
        return super().__new__(mcs, name, bases, namespace)


class MyClass(metaclass=BasicMeta):
    pass


print(f"MyClass has attribute: {MyClass.added_by_metaclass}")
print()


# ==========================================
# Example 2: Metaclass with __init__
# ==========================================
print("=" * 50)
print("Example 2: Metaclass with __init__")
print("=" * 50)


class InitMeta(type):
    """
    __init__ is called after the class is created.
    """

    def __init__(cls, name, bases, namespace):
        print(f"Initializing class: {name}")
        super().__init__(name, bases, namespace)
        cls.class_attribute = "Set during init"


class AnotherClass(metaclass=InitMeta):
    pass


print(f"AnotherClass.class_attribute = {AnotherClass.class_attribute}")
print()


# ==========================================
# Example 3: Singleton with __call__ (CORRECT)
# ==========================================
print("=" * 50)
print("Example 3: Singleton Pattern (using __call__)")
print("=" * 50)


class SingletonMeta(type):
    """
    For Singleton, we need to control INSTANCE creation.
    __call__ is invoked when you call the class to create instances.
    """

    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            print(f"Creating first instance of {cls.__name__}")
            cls._instances[cls] = super().__call__(*args, **kwargs)
        else:
            print(f"Returning existing instance of {cls.__name__}")
        return cls._instances[cls]


class Database(metaclass=SingletonMeta):
    def __init__(self):
        self.connection = "Connected"


db1 = Database()  # Creates new instance
db2 = Database()  # Returns same instance
print(f"db1 is db2: {db1 is db2}")
print()


# ==========================================
# Example 4: Why __new__ doesn't work for Singleton
# ==========================================
print("=" * 50)
print("Example 4: Why __new__ DOESN'T work for Singleton")
print("=" * 50)


class WrongSingletonMeta(type):
    """
    This is WRONG for Singleton!
    __new__ controls METACLASS instance creation (the class itself).
    """

    _instance = None

    def __new__(mcs, name, bases, namespace):
        if mcs._instance is None:
            print(f"Creating metaclass instance (the class {name})")
            mcs._instance = super().__new__(mcs, name, bases, namespace)
        return mcs._instance


class ClassA(metaclass=WrongSingletonMeta):
    pass


class ClassB(metaclass=WrongSingletonMeta):
    pass


# This creates a problem - ClassA and ClassB are THE SAME CLASS!
print(f"ClassA is ClassB: {ClassA is ClassB}")  # True - BAD!
print(f"ClassA.__name__: {ClassA.__name__}")  # Shows 'ClassA'
print(f"ClassB.__name__: {ClassB.__name__}")  # Also shows 'ClassA'!

# The instances are NOT singletons:
a1 = ClassA()
a2 = ClassA()
print(f"a1 is a2: {a1 is a2}")  # False - not a singleton!
print()


# ==========================================
# Summary
# ==========================================
print("=" * 50)
print("SUMMARY")
print("=" * 50)
print("""
1. __new__ in metaclass:
   - Controls CLASS creation
   - Called when defining a class
   - Use for modifying class attributes/methods

2. __init__ in metaclass:
   - Called after class is created
   - Use for initializing class attributes

3. __call__ in metaclass:
   - Controls INSTANCE creation
   - Called when you do MyClass() to create instances
   - THIS is what you need for Singleton pattern!

For Singleton: Use __call__ to ensure only one instance is created.
""")
