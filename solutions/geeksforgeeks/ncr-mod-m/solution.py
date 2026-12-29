class Solution:
    def nCr(self, n, r):
        p=1000003
        if not hasattr(Solution,'fact'):
            from array import array
            Solution.fact=array('I',[1])
        f=Solution.fact
        ans=1
        while r:
            a,b=n%p,r%p
            if b>a: return 0
            for i in range(len(f),a+1): f.append(f[-1]*i%p)
            ans=ans*f[a]*pow(f[b]*f[a-b],p-2,p)%p
            n//=p
            r//=p
        return ans
