class Solution:
    def checkArithmeticSubarrays(self,nums,l,r):
        def valid(a,b):
            s=sorted(nums[a:b+1])
            return all(x+z==2*y for x,y,z in zip(s,s[1:],s[2:]))
        return [valid(a,b) for a,b in zip(l,r)]
