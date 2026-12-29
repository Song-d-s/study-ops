class Solution:
    def findCoins(self, numWays):
        n = len(numWays)
        ways = [1]+[0]*n
        coins = []
        for i,v in enumerate(numWays,1):
            if v==ways[i]:
                continue
            if v!=ways[i]+1:
                return []
            coins.append(i)
            for j in range(i,n+1):
                ways[j] += ways[j-i]
        return coins
