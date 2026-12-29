class Solution:
    def substrWithVowels(self, s1, s2):
        last=dict.fromkeys(s1,-1)
        ans=len(s2)+1
        for i,c in enumerate(s2):
            if c in last:
                last[c]=i
                j=min(last.values())
                if j>=0: ans=min(ans,i-j+1)
        return ans if ans<=len(s2) else -1
