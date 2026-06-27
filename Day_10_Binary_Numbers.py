import math
import os
import random
import re
import sys




n = int(input().strip())
binary_str = bin(n)[2:]

onesgroup = binary_str.split('0')
print(onesgroup)

maximun_ones  = max(len(i) for i in onesgroup)
print(maximun_ones)