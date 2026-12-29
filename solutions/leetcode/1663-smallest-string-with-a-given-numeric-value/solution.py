class Solution:
    def getSmallestString(self,n,k):
        q,r=divmod(k-n,25)
        if r: return 'a'*(n-q-1)+chr(97+r)+'z'*q
        return 'a'*(n-q)+'z'*q
