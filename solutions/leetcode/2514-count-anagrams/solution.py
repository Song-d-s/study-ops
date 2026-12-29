class Solution:
    def countAnagrams(self, s):
        from collections import Counter
        mod = 1000000007
        a = b = 1
        for word in s.split():
            count = Counter()
            for i,c in enumerate(word,1):
                count[c] += 1
                a = a*i%mod
                b = b*count[c]%mod
        return a*pow(b,-1,mod)%mod
