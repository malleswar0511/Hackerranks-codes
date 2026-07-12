#!/bin/python3

import math
import os
import random
import re
import sys


def lena_sort(n, c):
    min_comp = n - 1
    max_comp = n * (n - 1) // 2

    if (n > 1 and c < min_comp) or c > max_comp:
        return None

    if n == 1:
        return [1] if c == 0 else None

    def build(values, cost):
        if len(values) == 0:
            return []

        if len(values) == 1:
            return values if cost == 0 else None

        for root_pos in range(len(values)):
            left_size = root_pos
            right_size = len(values) - root_pos - 1

            min_left = max(0, left_size - 1)
            max_left = left_size * (left_size - 1) // 2

            min_right = max(0, right_size - 1)
            max_right = right_size * (right_size - 1) // 2

            remaining = cost - (len(values) - 1)

            if remaining < 0:
                continue

            for left_cost in range(min_left, max_left + 1):
                right_cost = remaining - left_cost

                if min_right <= right_cost <= max_right:
                    left = build(values[:root_pos], left_cost)
                    right = build(values[root_pos + 1:], right_cost)

                    if left is not None and right is not None:
                        return [values[root_pos]] + left + right

        return None


    values = list(range(1, n + 1))
    return build(values, c)

if __name__ == '__main__':
    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        l = int(first_multiple_input[0])

        c = int(first_multiple_input[1])

        # Write your code here
        result = lena_sort(l, c)

        if result is None:
            print(-1)
        else:
            print(*result)
        