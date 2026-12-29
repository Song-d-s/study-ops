class Solution:
    def numWays(self,s):
        mod=1000000007
        a=[i for i,x in enumerate(s) if x=='1']
        if not a: return (len(s)-1)*(len(s)-2)//2%mod
        k,r=divmod(len(a),3)
        if r: return 0
        return (a[k]-a[k-1])*(a[2*k]-a[2*k-1])%mod
