class Solution:
    def minimumSeconds(self, nums):
        from collections import defaultdict
        positions = defaultdict(list)
        for i,v in enumerate(nums):
            positions[v].append(i)
        ans = len(nums)
        for p in positions.values():
            p.append(p[0]+len(nums))
            ans = min(ans,max(b-a for a,b in zip(p,p[1:]))//2)
        return ans
