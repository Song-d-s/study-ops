class Solution:
    def numberOfWays(self, s, t, k):
        n = len(s)
        m = 1000000007
        pi = [0]*n
        j = 0
        for i in range(1,n):
            while j and t[i]!=t[j]:
                j = pi[j-1]
            j += t[i]==t[j]
            pi[i] = j
        j = count = 0
        for c in s+s[:-1]:
            while j and c!=t[j]:
                j = pi[j-1]
            j += c==t[j]
            if j==n:
                count += 1
                j = pi[j-1]
        sign = (-1)**(k%2)
        each = (pow(n-1,k,m)-sign)*pow(n,-1,m)%m
        return (each*count+sign*(s==t))%m
