class Solution:
    def unhappyFriends(self,n,preferences,pairs):
        partner={}
        for a,b in pairs:
            partner[a]=b
            partner[b]=a
        ranks=[{v:i for i,v in enumerate(row)} for row in preferences]
        ans=0
        for x,row in enumerate(preferences):
            for u in row:
                if u==partner[x]: break
                if ranks[u][x]<ranks[u][partner[u]]:
                    ans+=1
                    break
        return ans
