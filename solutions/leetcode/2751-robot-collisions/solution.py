class Solution:
    def survivedRobotsHealths(self, positions, healths, directions):
        stack = []
        for i in sorted(range(len(positions)),key=positions.__getitem__):
            if directions[i]=='R':
                stack.append(i)
                continue
            while stack and healths[i]:
                j = stack[-1]
                if healths[i]>healths[j]:
                    healths[i] -= 1
                    healths[j] = 0
                    stack.pop()
                elif healths[i]<healths[j]:
                    healths[j] -= 1
                    healths[i] = 0
                else:
                    healths[i] = healths[j] = 0
                    stack.pop()
        return [x for x in healths if x]
