class Solution:
    def dividePlayers(self, skill):
        skill.sort()
        target = skill[0]+skill[-1]
        ans = 0
        for i in range(len(skill)//2):
            a,b = skill[i],skill[-1-i]
            if a+b!=target:
                return -1
            ans += a*b
        return ans
