class Solution:
    def countSubsets(self, arr, k, d):
        mod = 1000000007
        n = len(arr)
        arr.sort()
        f = [1]*(n+1)
        for i in range(1,n+1): f[i] = f[i-1]*i%mod
        g = [1]*(n+1)
        g[n] = pow(f[n],mod-2,mod)
        for i in range(n,0,-1): g[i-1] = g[i]*i%mod
        l = ans = 0
        for i,x in enumerate(arr):
            while x-arr[l]>d: l += 1
            if i-l>=k-1: ans += f[i-l]*g[i-l-k+1]%mod
        return ans*g[k-1]%mod
