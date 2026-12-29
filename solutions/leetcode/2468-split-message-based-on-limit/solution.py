class Solution:
    def splitMessage(self, message, limit):
        digits = 0
        for n in range(1,len(message)+1):
            d = len(str(n))
            if 2*d+3>=limit:
                break
            digits += d
            if n*(limit-3-d)-digits>=len(message):
                ans = []
                j = 0
                for i in range(1,n+1):
                    suffix = f'<{i}/{n}>'
                    end = j+limit-len(suffix)
                    ans.append(message[j:end]+suffix)
                    j = end
                return ans
        return []
