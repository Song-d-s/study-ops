class Solution:
    def wordSubsets(self,words1,words2):
        from collections import Counter
        need=Counter()
        for word in words2: need|=Counter(word)
        return [w for w in words1 if not need-Counter(w)]
