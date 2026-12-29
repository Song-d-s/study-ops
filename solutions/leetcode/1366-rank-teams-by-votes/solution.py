class Solution:
    def rankTeams(self,votes):
        ranks={x:[0]*len(votes[0]) for x in votes[0]}
        for vote in votes:
            for i,c in enumerate(vote): ranks[c][i]-=1
        return ''.join(sorted(ranks,key=lambda c:(ranks[c],c)))
