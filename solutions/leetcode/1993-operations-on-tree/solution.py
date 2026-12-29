class LockingTree:
    def __init__(self, parent):
        self.parent = parent
        self.owner = [None]*len(parent)
        self.children = [[] for _ in parent]
        for i,p in enumerate(parent):
            if p != -1:
                self.children[p].append(i)

    def lock(self, num, user):
        if self.owner[num] is not None:
            return False
        self.owner[num] = user
        return True

    def unlock(self, num, user):
        if self.owner[num] != user:
            return False
        self.owner[num] = None
        return True

    def upgrade(self, num, user):
        cur = num
        while cur != -1:
            if self.owner[cur] is not None:
                return False
            cur = self.parent[cur]
        stack = self.children[num][:]
        found = False
        while stack:
            v = stack.pop()
            if self.owner[v] is not None:
                found = True
                self.owner[v] = None
            stack.extend(self.children[v])
        return found and self.lock(num,user)
