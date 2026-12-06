#!/usr/bin/env python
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


def list_map_emails(emails):
    return list(map(lambda email: email if email.endswith('@gmail.com') else None,
               emails))


def main():
    emails = [
        'john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
        'anna@live.com', 'philipp@gmail.com',
    ] * 5
    functions = [
        ('a list comprehension', list_comprehension),
        ('a loop', loop),
        ('a map', map_emails),
    ]
    results = []
    for name, function in functions:
        duration = timeit.timeit(lambda: function(emails), number=10000)
        results.append((duration, name))
    results.sort(key=lambda result: result[0])
    print(f'It is better to use {results[0][1]}')
    print(' vs '.join(str(duration) for duration, name in results))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Error: {error}')
