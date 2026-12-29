class Solution:
    def peopleAwareOfSecret(self, n, delay, forget):
        mod = 1000000007
        new = [0]*(n+1)
        new[1] = 1
        sharing = 0
        for i in range(2,n+1):
            if i>delay:
                sharing += new[i-delay]
            if i>forget:
                sharing -= new[i-forget]
            sharing %= mod
            new[i] = sharing
        return sum(new[n-forget+1:])%mod
