class Solution:
    def insert(self, list, idx, val):
        list.insert(idx, val)
    def update(self, list, idx, val):
        list[idx] = val
    def remove(self, list, idx):
        return list.pop(idx)
    def pop(self, list):
        return list.pop() if list else -1
    def clear(self, list):
        list.clear()
