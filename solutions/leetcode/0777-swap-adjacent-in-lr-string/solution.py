class Solution:
    def canTransform(self,start,result):
        if start.replace('X','')!=result.replace('X',''): return False
        a=[i for i,c in enumerate(start) if c!='X']
        b=[i for i,c in enumerate(result) if c!='X']
        for i,j in zip(a,b):
            if start[i]=='L' and i<j: return False
            if start[i]=='R' and i>j: return False
        return True
