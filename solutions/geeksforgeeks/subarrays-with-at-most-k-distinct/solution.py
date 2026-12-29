class Solution:
    def countAtMostK(self, arr, k):
        f={}
        l=ans=0
        for i,x in enumerate(arr):
            f[x]=f.get(x,0)+1
            while len(f)>k:
                y=arr[l]
                f[y]-=1
                if not f[y]: del f[y]
                l+=1
            ans+=i-l+1
        return ans
