class Solution:
    def closestTarget(self, words, target, startIndex):
        n = len(words)
        gaps = [abs(i-startIndex) for i,w in enumerate(words) if w == target]
        return min((min(d,n-d) for d in gaps),default=-1)
