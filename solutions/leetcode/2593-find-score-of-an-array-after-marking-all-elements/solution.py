class Solution:
    def findScore(self, nums):
        marked = set()
        score = 0
        for i in sorted(range(len(nums)),key=nums.__getitem__):
            if i not in marked:
                score += nums[i]
                marked.update((i-1,i,i+1))
        return score
