class Solution:
    def reachNumber(self,target):
        target=abs(target)
        total=k=0
        while total<target or (total-target)%2:
            k+=1
            total+=k
        return k
