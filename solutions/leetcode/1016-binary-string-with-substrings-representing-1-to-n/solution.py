class Solution:
    def queryString(self,s,n):
        if n>len(s)**2: return False
        return all(bin(i)[2:] in s for i in range(n,n//2,-1))
