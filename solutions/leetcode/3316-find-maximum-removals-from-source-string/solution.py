class Solution:
    def maxRemovals(self, source, pattern, targetIndices):
        targets = set(targetIndices)
        positions = {}
        for j in reversed(range(len(pattern))):
            positions.setdefault(pattern[j],[]).append(j)
        dp = [0]+[len(source)+1]*len(pattern)
        for i,c in enumerate(source):
            cost = int(i in targets)
            for j in positions.get(c,[]):
                dp[j+1] = min(dp[j+1],dp[j]+cost)
        return len(targets)-dp[-1]
