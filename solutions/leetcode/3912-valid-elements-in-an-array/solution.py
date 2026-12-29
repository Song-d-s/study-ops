class Solution:
    def findValidElements(self, nums):
        valid = [False]*len(nums)
        for indices in (range(len(nums)), range(len(nums)-1,-1,-1)):
            high = 0
            for i in indices:
                if nums[i] > high:
                    high = nums[i]
                    valid[i] = True
        return [x for i,x in enumerate(nums) if valid[i]]
