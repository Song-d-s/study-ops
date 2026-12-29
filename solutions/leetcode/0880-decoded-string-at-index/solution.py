class Solution:
    def decodeAtIndex(self,s,k):
        size=0
        for c in s:
            size=size*int(c) if c.isdigit() else size+1
        for c in reversed(s):
            k%=size
            if c.isdigit(): size//=int(c)
            elif not k: return c
            else: size-=1
