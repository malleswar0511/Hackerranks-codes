def countingsort(arr):
    # arr_len = len(arr)-1
    count = [0] * max(100,max(arr)+1)
    for num in arr:
        count[num] += 1

    return count

n = int(input().strip())
arr = list(map(int, input().split()))

result = countingsort(arr)

print(*result)