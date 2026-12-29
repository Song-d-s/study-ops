class Solution:
    def maxPathSum(self, a, b):
        i=j=x=y=0
        while i<len(a) and j<len(b):
            if a[i]<b[j]: x+=a[i]; i+=1
            elif a[i]>b[j]: y+=b[j]; j+=1
            else:
                x=y=max(x,y)+a[i]
                i+=1
                j+=1
        return max(x+sum(a[i:]),y+sum(b[j:]))
