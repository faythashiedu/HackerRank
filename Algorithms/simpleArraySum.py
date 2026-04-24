import math
import os
import random
import re
import sys

#
# Complete the 'simpleArraySum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY ar as parameter.
#

def simpleArraySum(ar):
    sumArr = 0
    
    for i in ar:
        sumArr += i
    return sumArr

print(simpleArraySum([1, 2, 3, 4, 10, 11]))
