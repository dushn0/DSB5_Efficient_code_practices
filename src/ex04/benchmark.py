#!/usr/bin/env python
import random
import timeit
from collections import Counter


def count_numbers(numbers):
    counts = dict.fromkeys(range(101), 0)
    for number in numbers:
        counts[number] += 1
    return counts


def top_ten(numbers):
    counts = count_numbers(numbers)
    return dict(sorted(counts.items(), key=lambda item: item[1],
                       reverse=True)[:10])


def counter_numbers(numbers):
    return Counter(numbers)


def counter_top_ten(numbers):
    return dict(Counter(numbers).most_common(10))


def main():
    numbers = [random.randint(0, 100) for _ in range(1_000_000)]
    functions = [
        ('my function', count_numbers),
        ('Counter', counter_numbers),
        ('my top', top_ten),
        ("Counter's top", counter_top_ten),
    ]
    for name, function in functions:
        duration = timeit.timeit(lambda: function(numbers), number=1)
        print(f'{name}: {duration}')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Error: {error}')
