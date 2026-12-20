# A non-empty array A consisting of N integers (positive AND negative) is given. Array A represents numbers on a tape
# Given 0 < P < N, minimize sum(A[P:N]) - sum(A[1:P])
# Input: An array A of random integers within the range [−1,000..1,000]
# Output: min(sum(A[P:N]) - sum(A[1:P]))

# Key concepts:
# prefix_sums(A) precomputes sum(A[P]) for all values of P (outputs an array)
# prefix_sums(A[:P]) and prefix_sums(A[P:]) are mirrored portions (two different arrays)
# prefix_sums(A[index++]) - prefix_sums(A[index--]) precomputes every portion difference (arrays subtracting)
# We are just calculating the minimum value, so no need to calculate index P, accounting positive AND negative
# Conclusion: min(prefix_sum(A[i++]) - prefix_sum(A[i--])) returns the minimum difference at any point P

def tape_equilibrium(A):
    # Base case: if 2 or fewer integers just return the absolute difference
    if len(A) <= 2:
        return abs(sum(A[:len(A) - 1]) - A[-1])
    B = A.copy()
    # Precompute bidirectional prefix sums of A[index++], A[index--]
    for i in range(1, len(A)):
        A[i] = A[i] + A[i - 1]
        B[len(A) - i - 1] = B[len(A) - i - 1] + B[len(A) - i]
    # Precompute all differences between bidirectional prefix sums
    for i in range(1, len(A)):
        A[i - 1] = abs(A[i - 1] - B[i])
    # Return the minimum between bidirectional prefix sums
    return(min(A[:-1]))


print(tape_equilibrium([1,4,4,2,3,4,5,43,54,3,2,34,23]))