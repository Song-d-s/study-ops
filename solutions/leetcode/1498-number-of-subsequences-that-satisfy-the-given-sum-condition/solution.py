class Solution:
    def numSubseq(self,nums,target):
        nums.sort()
        l,r=0,len(nums)-1
        mod=1000000007
        ans=0
        while l<=r:
            if nums[l]+nums[r]>target: r-=1
            else:
                ans=(ans+pow(2,r-l,mod))%mod
                l+=1
        return ans
