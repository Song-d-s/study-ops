class Solution:
    def minimumTotalCost(self, nums1, nums2):
        from collections import Counter
        counts = Counter()
        ans = n = 0
        for i,(a,b) in enumerate(zip(nums1,nums2)):
            if a==b:
                counts[a] += 1
                ans += i
                n += 1
        if not n:
            return 0
        x,c = counts.most_common(1)[0]
        for i,(a,b) in enumerate(zip(nums1,nums2)):
            if 2*c<=n:
                break
            if a!=b and a!=x and b!=x:
                ans += i
                n += 1
        return ans if 2*c<=n else -1
