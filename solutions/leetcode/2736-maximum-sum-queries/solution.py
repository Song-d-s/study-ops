class Solution:
    def maximumSumQueries(self, nums1, nums2, queries):
        from bisect import bisect_left
        points = sorted(zip(nums1,nums2))
        keys = []
        scores = []
        ans = [-1]*len(queries)
        for i in sorted(range(len(queries)),key=lambda i:-queries[i][0]):
            x,y = queries[i]
            while points and points[-1][0]>=x:
                a,b = points.pop()
                while scores and scores[-1]<=a+b:
                    scores.pop()
                    keys.pop()
                if not keys or keys[-1]<b:
                    keys.append(b)
                    scores.append(a+b)
            j = bisect_left(keys,y)
            if j<len(keys):
                ans[i] = scores[j]
        return ans
