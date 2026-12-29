class Solution:
    def findFibSubset(self, arr):
        a,b = 0,1
        limit = max(arr)
        fib = set()
        while a<=limit:
            fib.add(a)
            a,b = b,a+b
        return [x for x in arr if x in fib]
