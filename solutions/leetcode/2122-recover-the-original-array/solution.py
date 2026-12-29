class Solution:
    def recoverArray(self, nums):
        from collections import Counter
        nums.sort()
        for y in sorted(set(nums)):
            diff = y-nums[0]
            if not diff or diff%2:
                continue
            counts = Counter(nums)
            result = []
            for x in nums:
                if counts[x]:
                    if not counts[x+diff]:
                        break
                    counts[x] -= 1
                    counts[x+diff] -= 1
                    result.append(x+diff//2)
            else:
                return result
        return []
