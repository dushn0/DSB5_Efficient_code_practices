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


def main():
    emails = [
        'john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
        'anna@live.com', 'philipp@gmail.com',
    ] * 5
    loop_time = timeit.timeit(lambda: loop(emails), number=90_000)
    list_time = timeit.timeit(
        lambda: list_comprehension(emails), number=90_000
    )
    if list_time <= loop_time:
        print('It is better to use a list comprehension')
    else:
        print('It is better to use a loop')
    print(' vs '.join(str(value) for value in sorted([loop_time, list_time])))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Error: {error}')
