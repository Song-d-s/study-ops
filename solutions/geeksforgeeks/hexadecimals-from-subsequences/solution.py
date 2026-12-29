class Solution:
    def countOfDistinctNo(self, s):
        from collections import Counter
        mod=1000000007
        fact=[1]
        for i in range(1,len(s)+1): fact.append(fact[-1]*i%mod)
        inv=[pow(x,mod-2,mod) for x in fact]
        def pack(a): return int.from_bytes(b''.join(x.to_bytes(10,'little') for x in a),'little')
        dp=[1]
        for c in sorted(Counter(s).values()):
            prod=pack(dp)*pack(inv[:c+1])
            buf=prod.to_bytes((len(dp)+c)*10,'little')
            dp=[int.from_bytes(buf[i:i+10],'little')%mod for i in range(0,len(buf),10)]
        return (sum(x*y for x,y in zip(dp,fact))-1)%mod
