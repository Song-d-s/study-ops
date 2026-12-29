class Solution:
    def maxDistance(self,position,m):
        position.sort()
        lo,hi=1,(position[-1]-position[0])//(m-1)
        while lo<hi:
            d=(lo+hi+1)//2
            prev=position[0]
            count=1
            for x in position:
                if x-prev>=d:
                    count+=1
                    prev=x
            if count>=m: lo=d
            else: hi=d-1
        return lo
