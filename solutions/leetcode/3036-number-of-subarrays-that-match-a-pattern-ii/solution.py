class Solution:
    def countMatchingSubarrays(self, nums, pattern):
        t = pattern+[2]+[(b>a)-(b<a) for a,b in zip(nums,nums[1:])]
        pi = [0]*len(t)
        ans = j = 0
        for i in range(1,len(t)):
            while j and t[i]!=t[j]:
                j = pi[j-1]
            j += t[i]==t[j]
            pi[i] = j
            ans += j==len(pattern)
        return ans
