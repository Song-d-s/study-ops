class Solution:
    def closestPalindrome(self, n):
        num=int(n)
        n=str(num)
        k=len(n)
        prefix=int(n[:(k+1)//2])
        opts={10**(k-1)-1,10**k+1}
        for x in range(max(0,prefix-1),prefix+2):
            p=str(x)
            opts.add(int(p+p[::-1][k%2:]))
        return str(min(opts,key=lambda v:(abs(v-num),v)))
