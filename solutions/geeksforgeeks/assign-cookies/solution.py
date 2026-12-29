class Solution:
    def maxChildren(self, greed, cookie):
        greed.sort()
        i = 0
        for size in sorted(cookie):
            if i<len(greed) and size>=greed[i]:
                i += 1
        return i
