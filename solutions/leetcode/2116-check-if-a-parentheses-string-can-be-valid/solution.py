class Solution:
    def canBeValid(self, s, locked):
        if len(s)%2:
            return False
        low = high = 0
        for ch,lock in zip(s,locked):
            low = max(0,low+(1 if lock=='1' and ch=='(' else -1))
            high += -1 if lock=='1' and ch==')' else 1
            if high<0:
                return False
        return low==0
