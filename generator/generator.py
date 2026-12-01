# Task 1: Fibonacci Iterator 
class Fibonacci:
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration

        current = self.a
        self.a, self.b = self.b, self.a + self.b
        return current


print("Fibonacci numbers below 10:")

for number in Fibonacci(10):
    print(number)


 # Task 2: Timer Decorator
import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Execution time: {end - start:.6f} seconds")

        return result

    return wrapper


@timer
def add_numbers():
    return sum(range(1000000))


result = add_numbers()

print("Result:", result)
print("Function name:", add_numbers.__name__)