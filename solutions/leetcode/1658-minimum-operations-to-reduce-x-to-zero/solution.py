class Solution:
    def minOperations(self,nums,x):
        target=sum(nums)-x
        if target<0: return -1
        l=s=0
        best=-1
        for i,v in enumerate(nums):
            s+=v
            while s>target:
                s-=nums[l]
                l+=1
            if s==target: best=max(best,i-l+1)
        return len(nums)-best if best>=0 else -1
