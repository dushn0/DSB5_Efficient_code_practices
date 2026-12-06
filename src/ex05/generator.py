#!/usr/bin/env python
import sys


def read_file(path):
    with open(path, encoding='utf-8') as file:
        for line in file:
            yield line


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('Usage: generator.py path/to/ratings.csv')
        if sys.platform == 'win32':
            import os
            import psutil
        else:
            import resource

        for line in read_file(sys.argv[1]):
            pass

        if sys.platform == 'win32':
            process = psutil.Process(os.getpid())
            peak_memory = process.memory_info().peak_wset / 1024 ** 3
            cpu_times = process.cpu_times()
            cpu_time = cpu_times.user + cpu_times.system
        else:
            usage = resource.getrusage(resource.RUSAGE_SELF)
            memory_unit = 1 if sys.platform == 'darwin' else 1024
            peak_memory = usage.ru_maxrss * memory_unit / 1024 ** 3
            cpu_time = usage.ru_utime + usage.ru_stime
        print(f'Peak Memory Usage = {peak_memory:.3f} GB')
        print(f'User Mode Time + System Mode Time = {cpu_time:.2f}s')
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
