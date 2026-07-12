def runningTime(arr):
    no_of_shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            no_of_shifts += 1
            j -= 1

        arr[j + 1] = key

    return no_of_shifts




n = int(input().strip())
arr = list(map(int, input().rstrip().split()))
result = runningTime(arr)
print(result)

    

    