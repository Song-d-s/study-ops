class Solution:
    def minimumTeachings(self,n,languages,friendships):
        from collections import Counter
        known=[set()]+list(map(set,languages))
        users=set()
        for a,b in friendships:
            if known[a].isdisjoint(known[b]): users.update([a,b])
        c=Counter(x for i in users for x in known[i])
        return len(users)-max(c.values(),default=0)
