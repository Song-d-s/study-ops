class Solution:
    def minTime(self, skill, mana):
        from itertools import accumulate
        prefix = list(accumulate(skill,initial=0))
        start = 0
        for a,b in zip(mana,mana[1:]):
            start += max(prefix[i+1]*a-prefix[i]*b for i in range(len(skill)))
        return start+prefix[-1]*mana[-1]
