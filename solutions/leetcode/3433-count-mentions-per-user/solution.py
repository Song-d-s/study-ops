class Solution:
    def countMentions(self, numberOfUsers, events):
        n = numberOfUsers
        online = [0]*n
        ans = [0]*n
        for kind,time,data in sorted(events,key=lambda e:(int(e[1]),e[0]=='MESSAGE')):
            t = int(time)
            if kind=='OFFLINE':
                online[int(data)] = t+60
            elif data in ('HERE','ALL'):
                for i in range(n):
                    ans[i] += data=='ALL' or online[i]<=t
            else:
                for token in data.split():
                    ans[int(token[2:])] += 1
        return ans
