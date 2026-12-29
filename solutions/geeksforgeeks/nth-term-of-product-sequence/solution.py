class Solution:
    def findNthTerm(self, n, arr):
        mod=1000000007
        k=len(arr)
        prod=1
        for v in arr: prod=prod*v%mod
        for i in range(n-k):
            j=i%k
            old=arr[j]
            arr[j]=prod
            prod=prod*prod*pow(old,mod-2,mod)%mod
        return prod
