class Solution:
    def countFreq(self, s1, s2):
        m=len(s2)
        pi=[0]*m
        j=0
        for i in range(1,m):
            while j and s2[j]!=s2[i]: j=pi[j-1]
            if s2[i]==s2[j]: j+=1
            pi[i]=j
        j=ans=0
        for c in s1:
            while j and s2[j]!=c: j=pi[j-1]
            if s2[j]==c: j+=1
            if j==m:
                ans+=1
                j=pi[j-1]
        return ans
