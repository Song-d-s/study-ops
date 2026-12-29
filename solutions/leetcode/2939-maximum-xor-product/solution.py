class Solution:
    def maximumXorProduct(self, a, b, n):
        x,y = (a>>n)<<n,(b>>n)<<n
        for i in reversed(range(n)):
            bit = 1<<i
            if not ((a^b)&bit):
                x |= bit
                y |= bit
            elif x<y:
                x |= bit
            else:
                y |= bit
        return x*y%1000000007
