class Solution:
    def maxSubseq(self, s, k):
        a=[]
        size=len(s)-k
        for c in s:
            while k and a and a[-1]<c:
                a.pop()
                k-=1
            a.append(c)
        return ''.join(a[:size])
