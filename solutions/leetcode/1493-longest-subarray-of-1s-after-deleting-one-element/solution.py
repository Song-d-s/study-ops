class Solution:
    def longestSubarray(self,nums):
        left=zeros=ans=0
        for i,x in enumerate(nums):
            zeros+=1-x
            while zeros>1:
                zeros-=1-nums[left]
                left+=1
            ans=max(ans,i-left)
        return ans
