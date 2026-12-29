class Solution:
    def minDeletionSize(self,strs):
        n=len(strs)-1
        fixed=set()
        ans=0
        for col in zip(*strs):
            if any(col[i]>col[i+1] for i in range(n) if i not in fixed):
                ans+=1
            else:
                fixed.update(i for i in range(n) if col[i]<col[i+1])
        return ans
