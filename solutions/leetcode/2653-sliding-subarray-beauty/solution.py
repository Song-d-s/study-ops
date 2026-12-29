class Solution:
    def getSubarrayBeauty(self, nums, k, x):
        freq = [0]*51
        ans = []
        for i,v in enumerate(nums):
            if v<0:
                freq[v+50] += 1
            if i>=k and nums[i-k]<0:
                freq[nums[i-k]+50] -= 1
            if i>=k-1:
                need = x
                for j in range(50):
                    need -= freq[j]
                    if need<=0:
                        ans.append(j-50)
                        break
                else:
                    ans.append(0)
        return ans
