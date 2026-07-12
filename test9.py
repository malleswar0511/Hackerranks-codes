# closest numbers
import math
import os
import random
import re
import sys


def closestNumbers(arr):
    arr.sort()
    
    
    min_diff = float('inf')
    
    for i in range(len(arr)-1):
        diff = arr[i + 1] - arr[i]
        if diff < min_diff:
            
            min_diff=diff
            
            
    result = []
    for i in range(len(arr)-1):
        if arr[i+1]-arr[i]==min_diff:
            result.append(arr[i])
            result.append(arr[i+1])
    return result

 
if __name__ == '__main__':
    

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = closestNumbers(arr)
    print(result)


            