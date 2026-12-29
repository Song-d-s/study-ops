class Solution:
    def commonSlot(self, slots1, slots2, d):
        slots1.sort()
        slots2.sort()
        i=j=0
        while i<len(slots1) and j<len(slots2):
            a,b=slots1[i]
            x,y=slots2[j]
            start=max(a,x)
            if start+d<=min(b,y): return [start,start+d]
            if b<y: i+=1
            else: j+=1
        return []
