class Solution:
    def kSmallest(self, arr, k):
        from collections import Counter
        counts = Counter(sorted(arr)[:k])
        ans = []
        for x in arr:
            if counts[x]:
                ans.append(x)
                counts[x] -= 1
        return ans
