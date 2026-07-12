# insertion_sort2
def insertion_sort(n, arr):
    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
        print(*arr)


n = 6
arr = [1, 4, 3, 5, 6, 2]

insertion_sort(n, arr)