class Solution:
    def largestWordCount(self, messages, senders):
        from collections import Counter
        totals = Counter()
        for message,sender in zip(messages,senders):
            totals[sender] += message.count(' ')+1
        return max(totals,key=lambda name:(totals[name],name))
