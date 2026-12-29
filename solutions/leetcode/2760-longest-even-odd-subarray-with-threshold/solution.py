class Solution:
    def longestAlternatingSubarray(self, nums, threshold):
        current = best = 0
        for x in nums:
            if x > threshold:
                current = 0
            elif x % 2 == current % 2:
                current += 1
            else:
                current = int(x%2 == 0)
            best = max(best,current)
        return best
