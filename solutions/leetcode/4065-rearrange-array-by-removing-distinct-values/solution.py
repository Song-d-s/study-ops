class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        from collections import Counter

        freq = Counter(nums)
        rounds = [[] for _ in range(max(freq.values()))]
        for x in sorted(freq):
            for r in range(freq[x]):
                rounds[r].append(x)
        return [x for group in rounds for x in group]
