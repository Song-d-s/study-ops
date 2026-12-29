class Solution:
    def minOperations(self, nums, target):
        if sum(nums)<target:
            return -1
        counts = [0]*33
        for x in nums:
            counts[x.bit_length()-1] += 1
        ans = 0
        for i in range(31):
            if target>>i&1:
                j = i
                while not counts[j]:
                    j += 1
                while j>i:
                    counts[j] -= 1
                    counts[j-1] += 2
                    ans += 1
                    j -= 1
                counts[i] -= 1
            counts[i+1] += counts[i]//2
        return ans
