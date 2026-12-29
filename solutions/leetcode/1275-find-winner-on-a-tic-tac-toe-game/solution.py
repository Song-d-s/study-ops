class Solution:
    def tictactoe(self, moves):
        scores = [0] * 8
        for turn, (r, c) in enumerate(moves):
            value = 1 if turn % 2 == 0 else -1
            scores[r] += value
            scores[3+c] += value
            if r == c:
                scores[6] += value
            if r + c == 2:
                scores[7] += value
            if 3 * value in scores:
                return 'A' if value == 1 else 'B'
        return 'Draw' if len(moves) == 9 else 'Pending'
