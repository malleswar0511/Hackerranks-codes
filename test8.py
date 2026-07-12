#!/bin/python3

import math
import os
import random
import re
import sys


def countSort(arr):
    # Find the maximum key
    max_key = max(int(item[0]) for item in arr)

    # Create buckets
    result = [[] for _ in range(max_key + 1)]

    # Fill buckets
    for i in range(len(arr)):
        index = int(arr[i][0])

        # Replace first half with '-'
        value = "-" if i < len(arr) // 2 else arr[i][1]

        result[index].append(value)

    # Flatten and print
    output = []

    for bucket in result:
        output.extend(bucket)

    print(*output)


if __name__ == '__main__':
    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(input().split())

    countSort(arr)