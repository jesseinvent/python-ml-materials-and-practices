

import multiprocessing
import math
import sys
import time

# Increase the minimum number of digits from integer conversion
sys.set_int_max_str_digits(100000)

## Function to compute factorials of a given number

def computeFactorials(number):
    print(f"Computer factorial of number {number}")
    result = math.factorial(number)
    print(f"Factorial of {number} is {result}")
    return result


if __name__ == "__main__":
    numbers=[5000, 6000, 700, 8000]
    
    startTime = time.time()
    
    with multiprocessing.Pool() as pool:
        results = pool.map(computeFactorials, numbers)
        
    endTime = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {endTime - startTime} seconds")