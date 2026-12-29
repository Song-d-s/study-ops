class Solution:
    def numberOfWeeks(self, milestones):
        total = sum(milestones)
        return min(total, 2*(total-max(milestones))+1)
