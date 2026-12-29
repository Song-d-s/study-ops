class Solution:
    def beautifulSubsets(self, nums, k):
        from collections import Counter,defaultdict
        groups = defaultdict(Counter)
        for x in nums:
            groups[x%k][x] += 1
        total = 1
        for freq in groups.values():
            skip,take = 1,0
            prev = None
            for x in sorted(freq):
                ways = (1<<freq[x])-1
                allowed = skip if prev==x-k else skip+take
                skip,take = skip+take,allowed*ways
                prev = x
            total *= skip+take
        return total-1
