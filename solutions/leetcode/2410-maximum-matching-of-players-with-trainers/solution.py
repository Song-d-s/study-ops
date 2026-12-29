class Solution:
    def matchPlayersAndTrainers(self, players, trainers):
        players.sort()
        i = 0
        for x in sorted(trainers):
            if i<len(players) and players[i]<=x:
                i += 1
        return i
