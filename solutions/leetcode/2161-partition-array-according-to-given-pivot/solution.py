class Solution:
    def pivotArray(self, nums, pivot):
        return [x for x in nums if x<pivot]+[pivot]*nums.count(pivot)+[x for x in nums if x>pivot]
