class Solution:
    def taskSchedulerII(self, tasks, space):
        next_day = {}
        day = 0
        for task in tasks:
            day = max(day+1,next_day.get(task,0))
            next_day[task] = day+space+1
        return day
