class Solution:
    def secondGreaterElement(self, nums):
        first,second = [],[]
        ans = [-1]*len(nums)
        for i,x in enumerate(nums):
            while second and nums[second[-1]]<x:
                ans[second.pop()] = x
            tmp = []
            while first and nums[first[-1]]<x:
                tmp.append(first.pop())
            second.extend(reversed(tmp))
            first.append(i)
        return ans
