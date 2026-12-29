class Solution:
    def minDamage(self, power, damage, health):
        from fractions import Fraction
        order = [((h+power-1)//power,d) for d,h in zip(damage,health)]
        time = ans = 0
        for t,d in sorted(order,key=lambda x:Fraction(*x)):
            time += t
            ans += time*d
        return ans
