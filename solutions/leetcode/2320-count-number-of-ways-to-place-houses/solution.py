class Solution:
    def countHousePlacements(self, n):
        mod = 1000000007
        empty,house = 1,0
        for _ in range(n):
            empty,house = (empty+house)%mod,empty
        return (empty+house)**2%mod
