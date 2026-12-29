class Solution:
    def minimalKSum(self, nums, k):
        total = k*(k+1)//2
        for x in sorted(set(nums)):
            if x>k:
                break
            k += 1
            total += k-x
        return total
