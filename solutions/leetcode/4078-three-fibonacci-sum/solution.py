class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        # Three consecutive terms sum to twice the last term.
        a, b = 0, 1
        while 2 * b < n:
            a, b = b, a + b
        return 2 * b == n
