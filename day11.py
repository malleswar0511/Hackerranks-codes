#!/bin/python3

import math
import os
import random
import re
import sys

def hourglassSum(arr):
    rows = len(arr)
    cols = len(arr[0]) if rows > 0 else 0
    
    if rows < 0 or cols <3:
        return 0
        
    max_sum = float("-inf")
    for i in range(rows-2):
        for j in range(cols-2):
            top = arr[i][j]+arr[i][j+1]+arr[i][j+2]
            middle = arr[i+1][j+1]
            bottom = arr[i+2][j] +arr[i+2][j+1] + arr[i+2][j+2]
            total = top +middle + bottom
            if total > max_sum:
                max_sum = total
    return max_sum
    
    
    

if __name__ == '__main__':

    arr = []
    input_lines = [line for line in sys.stdin.read().splitlines() if line.strip()]
    num_of_rows = len(input_lines)
    for i in range(num_of_rows):
        arr.append(list(map(int, input_lines[i].rstrip().split())))
        
    result = hourglassSum(arr)
    print(result)