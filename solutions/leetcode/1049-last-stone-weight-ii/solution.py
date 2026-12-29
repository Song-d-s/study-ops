class Solution:
    def lastStoneWeightII(self,stones):
        bits=1
        for x in stones: bits|=bits<<x
        n=sum(stones)
        best=(bits&((1<<(n//2+1))-1)).bit_length()-1
        return n-2*best
