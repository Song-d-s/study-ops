class Solution:
    def generateSchedule(self, n):
        if n<5:
            return []
        if n==5:
            games = [(i,j) for i in range(n) for j in range(n) if i!=j]
            result = []
            def dfs():
                if not games:
                    return True
                for i,(a,b) in enumerate(games):
                    if result and (a in result[-1] or b in result[-1]):
                        continue
                    result.append(games.pop(i))
                    if dfs():
                        return True
                    games.insert(i,result.pop())
                return False
            dfs()
            return result
        teams = list(range(n+n%2))
        ans = []
        for reverse in (False,True):
            for _ in range(len(teams)-1):
                row = []
                for i in range(len(teams)//2):
                    a,b = teams[i],teams[-1-i]
                    if max(a,b)<n:
                        row.append([b,a] if reverse else [a,b])
                if ans:
                    j = next(i for i,pair in enumerate(row) if set(pair).isdisjoint(ans[-1]))
                    row[0],row[j] = row[j],row[0]
                ans.extend(row)
                teams = [teams[0],teams[-1]]+teams[1:-1]
        return ans
