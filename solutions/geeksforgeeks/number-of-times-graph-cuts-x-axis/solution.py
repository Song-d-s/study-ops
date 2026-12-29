class Solution:
    def touchedXaxis(self, arr):
        y=ans=0
        for v in arr:
            if y and y*(y+v)<=0: ans+=1
            y+=v
        return ans
