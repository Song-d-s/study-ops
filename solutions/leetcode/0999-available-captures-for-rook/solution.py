class Solution:
    def numRookCaptures(self, board):
        r, c = next((i, j) for i, row in enumerate(board) for j, x in enumerate(row) if x == 'R')
        captures = 0
        for dr, dc in ((0,1),(0,-1),(1,0),(-1,0)):
            i, j = r+dr, c+dc
            while 0 <= i < 8 and 0 <= j < 8:
                if board[i][j] != '.':
                    captures += board[i][j] == 'p'
                    break
                i, j = i+dr, j+dc
        return captures
