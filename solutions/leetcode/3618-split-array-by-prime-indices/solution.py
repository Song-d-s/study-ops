class Solution:
    def splitArray(self, nums):
        n = len(nums)
        prime = [False,False]+[True]*n
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                for j in range(i*i,n,i):
                    prime[j] = False
        return abs(sum(x if prime[i] else -x for i,x in enumerate(nums)))
