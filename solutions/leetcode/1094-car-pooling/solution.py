class Solution:
    def carPooling(self,trips,capacity):
        from collections import Counter
        events=Counter()
        for n,a,b in trips:
            events[a]+=n
            events[b]-=n
        for x in sorted(events):
            capacity-=events[x]
            if capacity<0: return False
        return True
