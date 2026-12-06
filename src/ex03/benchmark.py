#!/usr/bin/env python
import sys
import timeit
from functools import reduce


def loop(number):
    total = 0
    for i in range(1, number + 1):
        total = total + i * i
    return total


def reduce_squares(number):
    return reduce(lambda total, i: total + i * i, range(1, number + 1), 0)


def main():
    if len(sys.argv) != 4:
        raise ValueError('Usage: benchmark.py loop|reduce calls N')
    functions = {'loop': loop, 'reduce': reduce_squares}
    name = sys.argv[1]
    if name not in functions:
        raise ValueError('Choose loop or reduce')
    calls = int(sys.argv[2])
    number = int(sys.argv[3])
    if calls < 0 or number < 0:
        raise ValueError('The number of calls and N must be non-negative')
    function = functions[name]
    print(timeit.timeit(lambda: function(number), number=calls))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
