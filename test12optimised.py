#!/bin/python3

import os


def getMedian(count, d):
    cumulative = 0

    # Odd number of trailing days
    if d % 2 == 1:
        target = d // 2 + 1

        for i in range(201):
            cumulative += count[i]

            if cumulative >= target:
                return i

    # Even number of trailing days
    else:
        first = None
        second = None

        target1 = d // 2
        target2 = target1 + 1

        for i in range(201):
            cumulative += count[i]

            if first is None and cumulative >= target1:
                first = i

            if cumulative >= target2:
                second = i
                break

        return (first + second) / 2


def activityNotifications(expenditure, d):
    notifications = 0

    # expenditure values are guaranteed to be in range [0,200]
    count = [0] * 201

    # Initialize frequency array for first d days
    for i in range(d):
        count[expenditure[i]] += 1

    # Process remaining days
    for i in range(d, len(expenditure)):
        median = getMedian(count, d)

        if expenditure[i] >= 2 * median:
            notifications += 1

        # Remove oldest expenditure from window
        count[expenditure[i - d]] -= 1

        # Add current expenditure to window
        count[expenditure[i]] += 1

    return notifications


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n, d = map(int, input().split())

    expenditure = list(map(int, input().split()))

    result = activityNotifications(expenditure, d)

    fptr.write(str(result) + '\n')

    fptr.close()