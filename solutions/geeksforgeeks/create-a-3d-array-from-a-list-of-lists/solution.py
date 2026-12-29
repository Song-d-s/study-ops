class Solution:
    def create3DArray(self, data):
        import numpy as np
        from ast import literal_eval
        if isinstance(data, str):
            data = literal_eval(data)
        return np.array(data)
