class Solution:
    def generateUsernames(self, arr):
        reserved = set(arr)
        suffix = {}
        out = []
        for name in arr:
            if name not in suffix:
                suffix[name] = 1
                out.append(name)
                continue
            i = suffix[name]
            while name+str(i) in reserved:
                i += 1
            user = name+str(i)
            reserved.add(user)
            suffix[name] = i+1
            out.append(user)
        return out
