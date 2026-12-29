class Solution:
    def minimumOperations(self, nums, target):
        last = ans = 0
        for x,y in zip(nums,target):
            d = y-x
            if d*last<=0:
                ans += abs(d)
            else:
                ans += max(0,abs(d)-abs(last))
            last = d
        return ans
