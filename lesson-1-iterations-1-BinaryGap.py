# A binary gap is any maximal sequence of consecutive zeroes surrounded by ones
# Input: An integer within the range [1..2,147,483,647]
# Output: The length of its largest binary gap

# Key concepts:
# 2^3 => 1000; 2^4 => 10000; 2^N => 1...(N zeroes)
# 2^4 => 10000 (4 zeroes); (2^4)/2 = 2^3 => 1000 (3 zeroes)
# Conclusion 1: 2^N => 1...(N zeroes); (2^N)/(2^X) => 1...(N - X zeroes)
# Conclusion 2: Given M = 2^N + C; M => 1...01; M/(2^X) == 0, then X counts a binary gap

import math

def binary_gap(number):
    max = 0
    zeroes_count = 0
    # Eliminate all trailing zeroes
    while number % 2 == 0:
        number = math.floor(number/2)
    # Simultaneously reduce problem space while counting zeroes
    while number > 0:
        if number % 2 == 1:
            max = max if max > zeroes_count else zeroes_count
            zeroes_count = 0
        else:
            zeroes_count = zeroes_count + 1
        number = math.floor(number/2)
    return max

print(binary_gap(32))