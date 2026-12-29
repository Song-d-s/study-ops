class Solution:
    def executeInstructions(self, n, startPos, s):
        moves = {'L':(0,-1),'R':(0,1),'U':(-1,0),'D':(1,0)}
        ans = []
        for i in range(len(s)):
            r,c = startPos
            count = 0
            for ch in s[i:]:
                dr,dc = moves[ch]
                r += dr
                c += dc
                if not (0<=r<n and 0<=c<n):
                    break
                count += 1
            ans.append(count)
        return ans
