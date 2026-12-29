class Solution:
    def isWinner(self, player1, player2):
        def score(p):
            return sum(x * (2 if 10 in p[max(0,i-2):i] else 1) for i,x in enumerate(p))
        a, b = score(player1), score(player2)
        return 1 if a>b else 2 if b>a else 0
