# Insertion sort1

def insertion_sort(n,arr):
    val = arr[n-1]
    i = n-2
    
    while i >= 0 and arr[i] > val:
        arr[i+1] = arr[i]
        print(*arr)
        i -=1
    arr[i+1] = val
    print(*arr)
    

n = int(input())
arr = list(map(int, input().split()))

insertion_sort(n, arr)