class Solution:
    def carFleet(self,target,position,speed):
        fleets=0
        prev=-1
        for x,v in sorted(zip(position,speed),reverse=True):
            time=(target-x)/v
            if time>prev:
                fleets+=1
                prev=time
        return fleets
