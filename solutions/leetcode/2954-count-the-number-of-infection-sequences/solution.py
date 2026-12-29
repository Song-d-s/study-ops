class Solution:
    def numberOfSequence(self, n, sick):
        mod = 1000000007
        fact = [1]
        for i in range(1,n+1):
            fact.append(fact[-1]*i%mod)
        den = fact[sick[0]]*fact[n-1-sick[-1]]%mod
        power = 0
        for x,y in zip(sick,sick[1:]):
            gap = y-x-1
            den = den*fact[gap]%mod
            power += max(0,gap-1)
        ans = fact[n-len(sick)]*pow(den,-1,mod)%mod
        return ans*pow(2,power,mod)%mod
