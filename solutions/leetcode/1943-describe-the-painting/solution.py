class Solution:
    def splitPainting(self, segments):
        from collections import defaultdict
        delta = defaultdict(int)
        for a,b,c in segments:
            delta[a] += c
            delta[b] -= c
        ans = []
        prev = color = 0
        for x in sorted(delta):
            if color:
                ans.append([prev,x,color])
            color += delta[x]
            prev = x
        return ans
