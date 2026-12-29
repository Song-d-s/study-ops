class Solution:
    def minOperations(self,boxes):
        n=len(boxes)
        ans=[0]*n
        for indexes in (range(n),reversed(range(n))):
            count=cost=0
            for i in indexes:
                ans[i]+=cost
                count+=int(boxes[i])
                cost+=count
        return ans
