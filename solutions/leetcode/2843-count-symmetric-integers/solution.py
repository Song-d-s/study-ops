class Solution:
    def countSymmetricIntegers(self, low, high):
        def symmetric(n):
            s = str(n)
            k = len(s)//2
            return len(s)%2 == 0 and sum(map(int,s[:k])) == sum(map(int,s[k:]))
        return sum(symmetric(n) for n in range(low,high+1))
