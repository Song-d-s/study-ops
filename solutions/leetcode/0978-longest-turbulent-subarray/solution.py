class Solution:
    def maxTurbulenceSize(self,arr):
        up=down=ans=1
        for a,b in zip(arr,arr[1:]):
            if a<b: up,down=down+1,1
            elif a>b: up,down=1,up+1
            else: up=down=1
            ans=max(ans,up,down)
        return ans
