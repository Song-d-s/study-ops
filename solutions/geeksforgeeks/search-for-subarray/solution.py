class Solution:
    def search(self, a, b):
        m=len(b)
        pi=[0]*m
        j=0
        for i in range(1,m):
            while j and b[i]!=b[j]: j=pi[j-1]
            if b[i]==b[j]: j+=1
            pi[i]=j
        j=0
        ans=[]
        for i,x in enumerate(a):
            while j and x!=b[j]: j=pi[j-1]
            if x==b[j]: j+=1
            if j==m:
                ans.append(i-m+1)
                j=pi[j-1]
        return ans
