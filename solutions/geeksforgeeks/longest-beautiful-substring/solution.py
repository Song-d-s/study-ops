class Solution:
    def longestSubstring(self, s):
        pref=[0]
        stack=[0]
        for i,c in enumerate(s,1):
            pref.append(pref[-1]+(-2 if c in 'aeiou' else 1))
            if pref[i]<pref[stack[-1]]: stack.append(i)
        best=start=0
        for j in range(len(s),-1,-1):
            while stack and pref[stack[-1]]<=pref[j]:
                i=stack.pop()
                if j-i>=best: best,start=j-i,i
        return s[start:start+best] if best else "-1"
