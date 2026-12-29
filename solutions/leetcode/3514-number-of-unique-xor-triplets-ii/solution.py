class Solution:
    def uniqueXorTriplets(self, nums):
        values = set(nums)
        pairs = {a^b for a in values for b in values}
        return len({p^x for p in pairs for x in values})
