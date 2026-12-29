class Solution:
    def countPS(self, s):
        t='#'+'#'.join(s)+'#'
        rad=[0]*len(t)
        c=r=ans=0
        for i in range(len(t)):
            k=min(r-i,rad[2*c-i]) if i<r else 0
            while k<i and i+k+1<len(t) and t[i-k-1]==t[i+k+1]: k+=1
            rad[i]=k
            if i+k>r: c,r=i,i+k
            ans+=k//2
        return ans
