def quickSort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    equal = []
    right = []

    for i in arr:
        if i < pivot:
            left.append(i)
        elif i == pivot:
            equal.append(i)
        else:
            right.append(i)

    return quickSort(left) + equal + quickSort(right)
n = int(input().strip())
arr = list(map(int, input().rstrip().split()))
print(quickSort(arr))