class Solution:
    def subsetPair(self, arr, k):
        from collections import Counter
        c = Counter(x%k for x in arr)
        ans = 0
        for r in c:
            s = -r%k
            if r==s: ans += 1
            elif r<s or s not in c: ans += max(c[r],c[s])
        return ans
