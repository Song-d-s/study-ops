class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        from collections import defaultdict,deque
        users = defaultdict(list)
        need = {}
        for recipe,items in zip(recipes,ingredients):
            need[recipe] = len(items)
            for x in items:
                users[x].append(recipe)
        q = deque(supplies)
        ans = []
        while q:
            for recipe in users[q.popleft()]:
                need[recipe] -= 1
                if not need[recipe]:
                    ans.append(recipe)
                    q.append(recipe)
        return ans
