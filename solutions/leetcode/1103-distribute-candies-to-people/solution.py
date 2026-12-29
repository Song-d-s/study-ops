class Solution:
    def distributeCandies(self, candies, num_people):
        ans = [0] * num_people
        amount = 1
        while candies:
            take = min(candies, amount)
            ans[(amount-1) % num_people] += take
            candies -= take
            amount += 1
        return ans
