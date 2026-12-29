class Solution:
    def fact(self, n):
        import math
        if n<=15:
            s = str(math.factorial(n))
            return [int(s[0]),len(s)-1]
        v = math.lgamma(n+1)/math.log(10)
        p = int(v)
        return [int(10**(v-p)),p]
