# Given the permutation of all distinct natural numbers [1..(N + 1)], one number is missing
# Input: An array of distinct integers within the range [0..100,000]
# Output: The missing integer

# Key concepts:
# Array A has length M = N - 1 due to a missing element
# The sum of all natural numbers is (N^2 + N)/2 and N = M + 1
# Complete the sum: (N^2 + N)/2 => ((M + 1)^2 + (M + 1))/2 => (M^2 + 3M)/2 + 1
# This is akin to "completing the square" with a checksum
# Conclusion: (M^2 + 3M)/2 + 1 - sum(A) then returns the missing number

def missing_element(A):
    return int((len(A) * len(A) + 3 * len(A))/2 + 1 - sum(A))

print(missing_element([2, 3, 1, 4, 5, 6, 7, 9]))