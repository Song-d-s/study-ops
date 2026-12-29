class Solution:
    def maxDistance(self, colors):
        n = len(colors)
        a = max(i for i,x in enumerate(colors) if x != colors[0])
        b = next(i for i,x in enumerate(colors) if x != colors[-1])
        return max(a, n-1-b)
