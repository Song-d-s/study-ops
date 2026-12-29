class Solution:
    def sumImbalanceNumbers(self, nums):
        ans = 0
        for i,x in enumerate(nums):
            seen = {x}
            score = 0
            for v in nums[i+1:]:
                if v not in seen:
                    score += 1-(v-1 in seen)-(v+1 in seen)
                    seen.add(v)
                ans += score
        return ans
