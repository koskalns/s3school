import time

def slow_sum(values):
    total = 0
    for v in values:
        time.sleep(0.001)  # pretend each step is slow
        total += v
    return total

if __name__ == "__main__":
    nums = list(range(1000))
    print(slow_sum(nums))

numbers = [1, 2, 3, 4, 5]

def square_all(values):
    return [v * v for v in values]

def sum_all(values):
    """Return the sum of all the numbers in the list 'values'."""
    total = 0
    for v in values:
        total = total + v
    return total

if __name__ == "__main__":
    squared = square_all(numbers)
    print("Squared:", squared)
    print("Sum of Squared:", sum_all(squared))

