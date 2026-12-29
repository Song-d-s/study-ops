class Solution:
    def countMajoritySubarrays(self, nums, target):
        freq = {0:1}
        ans = less = prefix = 0
        for x in nums:
            if x==target:
                less += freq.get(prefix,0)
                prefix += 1
            else:
                prefix -= 1
                less -= freq.get(prefix,0)
            ans += less
            freq[prefix] = freq.get(prefix,0)+1
        return ans
