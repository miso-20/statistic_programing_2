
import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Elapsed time: {end - start:.6f} seconds")
        return result
    return wrapper


def sum_recursive(n):
    if n < 0:
        raise ValueError("n should be non-negative")
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)


print(sum_recursive(0))
print(sum_recursive(1))
print(sum_recursive(4))
print()


def sum_loop(n):
    if n < 0:
        raise ValueError("n should be non-negative")
    result = 0
    for value in range(1, n + 1):
        result = result + value
    return result


print(sum_loop(0))
print(sum_loop(1))
print(sum_loop(4))
print()


for n in range(6):
    print(n, sum_recursive(n), sum_loop(n))
print()


def fib_recursive(n):
    if n < 0:
        raise ValueError("n should be zero or a positive integer")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


print(fib_recursive(0))
print(fib_recursive(1))
print(fib_recursive(6))
print()


def fib_memo(n):
    if n < 0:
        raise ValueError("n should be zero or a positive integer")

    memo = {0: 0, 1: 1}

    def calculate(k):
        if k not in memo:
            memo[k] = calculate(k - 1) + calculate(k - 2)
        return memo[k]

    return calculate(n)


print(fib_memo(0))
print(fib_memo(1))
print(fib_memo(6))
print()


for n in range(11):
    print(n, fib_recursive(n), fib_memo(n))
print()


def fib_table(n):
    if n < 0:
        raise ValueError("n should be zero or a positive integer")

    if n < 2:
        return n

    table = [0] * (n + 1)
    table[1] = 1

    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]

    return table[n]


print(fib_table(0))
print(fib_table(1))
print(fib_table(6))
print()


timed_fib_recursive = timer(fib_recursive)
timed_fib_memo = timer(fib_memo)
timed_fib_table = timer(fib_table)



N = 40
print(N)
print(timed_fib_recursive(N))
print(timed_fib_memo(N))
print(timed_fib_table(N))
print()
