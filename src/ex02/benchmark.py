#!/usr/bin/env python
import sys
import timeit


def loop(emails):
    result = []
    for email in emails:
        if email.endswith('@gmail.com'):
            result.append(email)
    return result


def list_comprehension(emails):
    return [email for email in emails if email.endswith('@gmail.com')]


def map_emails(emails):
    return map(lambda email: email if email.endswith('@gmail.com') else None,
               emails)


def filter_emails(emails):
    return filter(lambda email: email.endswith('@gmail.com'), emails)


def main():
    if len(sys.argv) == 1:
        return
    if len(sys.argv) != 3:
        raise ValueError('Usage: benchmark.py function calls')
    functions = {
        'loop': loop,
        'list_comprehension': list_comprehension,
        'map': map_emails,
        'filter': filter_emails,
    }
    name = sys.argv[1]
    if name not in functions:
        raise ValueError('Choose loop, list_comprehension, map or filter')
    calls = int(sys.argv[2])
    if calls < 0:
        raise ValueError('The number of calls must be non-negative')
    emails = [
        'john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
        'anna@live.com', 'philipp@gmail.com',
    ] * 5
    function = functions[name]
    print(timeit.timeit(lambda: function(emails), number=calls))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
