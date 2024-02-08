#!/bin/python3

import utils.transport
import utils.session
import math
import os
import random
import re
import sys

#
# Complete the 'compareTriplets' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER_ARRAY a
#  2. INTEGER_ARRAY b
#

def compareTriplets(a:list, b:list) -> list:
    # Write your code here
    result_array = [0, 0]
    for i in range(len(a)):
        if a[i] > b[i]:
            result_array[0] += 1
        elif a[i] < b[i]:
            result_array[1] += 1
    return result_array

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    a = list(map(int, input().rstrip().split()))

    b = list(map(int, input().rstrip().split()))

    result = compareTriplets(a, b)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
