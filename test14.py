#!/bin/python3

import sys


def construct(n, c):
    min_cost = n - 1
    max_cost = n * (n + 1) // 2 - 1

    if c < min_cost or c > max_cost:
        return [-1]

    arr = list(range(1, n + 1))

    remaining = c

    for i in range(n - 1):
        remaining_positions = n - i
        min_remaining = (remaining_positions - 1)

        # maximum cost we can spend now
        spend = min(remaining - min_remaining + 1, remaining_positions)

        j = i + spend - 1

        arr[i:j + 1] = reversed(arr[i:j + 1])

        remaining -= spend

        if remaining == 0:
            break

    return arr


if __name__ == '__main__':
    q = int(input())

    for _ in range(q):
        l, c = map(int, input().split())

        result = construct(l, c)

        if result == [-1]:
            print(-1)
        else:
            print(*result)