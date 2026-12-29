class Solution:
    def longestValidSubstring(self, word, forbidden):
        bad = set(forbidden)
        start = best = 0
        for i in range(len(word)):
            for j in range(i,max(start-1,i-10),-1):
                if word[j:i+1] in bad:
                    start = j+1
                    break
            best = max(best,i-start+1)
        return best
