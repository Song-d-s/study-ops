class Solution:
    def longestCycle(self, edges):
        seen = [0]*len(edges)
        t = 1
        ans = -1
        for i in range(len(edges)):
            start = t
            while i!=-1 and not seen[i]:
                seen[i] = t
                t += 1
                i = edges[i]
            if i!=-1 and seen[i]>=start:
                ans = max(ans,t-seen[i])
        return ans
