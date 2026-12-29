class Solution:
    def findOriginalArray(self, changed):
        from collections import Counter
        remaining = Counter(changed)
        ans = []
        for x in sorted(remaining):
            while remaining[x]:
                remaining[x] -= 1
                if not remaining[2*x]:
                    return []
                remaining[2*x] -= 1
                ans.append(x)
        return ans
