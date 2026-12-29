class Solution:
    def maxAmount(self, initialCurrency, pairs1, rates1, pairs2, rates2):
        from collections import defaultdict
        def values(pairs,rates):
            graph = defaultdict(list)
            for (x,y),r in zip(pairs,rates):
                graph[x].append((y,r))
                graph[y].append((x,1/r))
            result = {initialCurrency:1.0}
            stack = [initialCurrency]
            while stack:
                x = stack.pop()
                for y,r in graph[x]:
                    if y not in result:
                        result[y] = result[x]*r
                        stack.append(y)
            return result
        a,b = values(pairs1,rates1),values(pairs2,rates2)
        return max(a[x]/b[x] for x in a.keys()&b.keys())
