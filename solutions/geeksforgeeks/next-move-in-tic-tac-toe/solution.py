class Solution:
    def findBestMove(self, board):
        from functools import lru_cache
        lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        @lru_cache(None)
        def score(s,turn):
            for a,b,c in lines:
                if s[a]!='_' and s[a]==s[b]==s[c]:
                    return (1+s.count('_'))*(1 if s[a]=='x' else -1)
            if '_' not in s: return 0
            other='o' if turn=='x' else 'x'
            choose=max if turn=='x' else min
            return choose(score(s[:i]+turn+s[i+1:],other) for i in range(9) if s[i]=='_')
        s=''.join(map(''.join,board))
        moves=[i for i,c in enumerate(s) if c=='_']
        if not moves: return [-1,-1]
        j=max(moves,key=lambda i:score(s[:i]+'x'+s[i+1:],'o'))
        return [j//3,j%3]
