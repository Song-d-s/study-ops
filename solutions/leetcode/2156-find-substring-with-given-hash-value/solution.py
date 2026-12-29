class Solution:
    def subStrHash(self, s, power, modulo, k, hashValue):
        h = 0
        p = pow(power,k,modulo)
        for i in range(len(s)-1,-1,-1):
            h = h*power+ord(s[i])-96
            if i+k<len(s):
                h -= (ord(s[i+k])-96)*p
            h %= modulo
            if i+k<=len(s) and h==hashValue:
                ans = i
        return s[ans:ans+k]
