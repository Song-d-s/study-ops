class Solution:
    def minOperations(self, queries):
        def cost(x):
            total = 0
            a = 1
            while a<=x:
                total += x-a+1
                a *= 4
            return total
        return sum((cost(r)-cost(l-1)+1)//2 for l,r in queries)
