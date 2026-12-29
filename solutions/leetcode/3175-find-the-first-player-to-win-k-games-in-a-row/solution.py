class Solution:
    def findWinningPlayer(self, skills, k):
        winner = wins = 0
        for i in range(1,len(skills)):
            if skills[i]>skills[winner]:
                winner = i
                wins = 0
            wins += 1
            if wins>=k:
                break
        return winner
