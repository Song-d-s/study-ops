class Solution:
    def wonderfulSubstrings(self,word):
        c=[0]*1024
        c[0]=1
        ans=mask=0
        for x in word:
            mask^=1<<(ord(x)-97)
            ans+=c[mask]
            for i in range(10): ans+=c[mask^(1<<i)]
            c[mask]+=1
        return ans
