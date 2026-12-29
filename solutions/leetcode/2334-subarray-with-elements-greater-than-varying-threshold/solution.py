class Solution:
    def validSubarraySize(self, nums, threshold):
        stack = [-1]
        for i,x in enumerate(nums+[0]):
            while stack[-1]!=-1 and nums[stack[-1]]>=x:
                v = nums[stack.pop()]
                k = i-stack[-1]-1
                if v*k>threshold:
                    return k
            stack.append(i)
        return -1
