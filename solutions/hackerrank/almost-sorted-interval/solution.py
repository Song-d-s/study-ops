import sys

# Increase recursion depth just in case, though we'll use iterative approach
sys.setrecursionlimit(2000000)

def solve(arr):
    n = len(arr)
    # An interval [L, R] (1-indexed) is almost sorted if arr[L] == min(arr[L..R]) and arr[R] == max(arr[L..R]).
    # Since arr is a permutation of 1..N, min(arr[L..R]) = arr[L] and max(arr[L..R]) = arr[R]
    # is equivalent to saying that the set of values {arr[L], arr[L+1], ..., arr[R]} equals the set of values {min, ..., max},
    # which is further equivalent to the range of values in arr[L..R] being equal to [arr[L], arr[R]]
    # and the indices having the property. But actually, for any L <= R,
    # if we let min_val = min(arr[L..R]) and max_val = max(arr[L..R]),
    # the condition is that the minimum is at L and the maximum is at R.
    #
    # Using Cartesian tree / monotonic stacks:
    # For each element R, we want to count how many L <= R satisfy:
    # min(arr[L..R]) == arr[L] and max(arr[L..R]) == arr[R].

    # Left and right bounds for the previous/next smaller/larger elements.
    # For a fixed R, as L decreases:
    # arr[L] must be the minimum in arr[L..R]. This means arr[L] must be > min_left[L] for all in between,
    # or more precisely, L can go back until it hits an element smaller than arr[L] (which would make that smaller element the minimum).
    # Wait, min(arr[L..R]) == arr[L] means arr[L] is smaller than all elements to its right up to R? No, smaller than all elements in arr[L..R].
    # Since arr[L] is the minimum of arr[L..R], arr[L] must be smaller than all elements in arr[L+1 .. R].
    # Similarly, arr[R] is the maximum of arr[L..R], so arr[R] must be larger than all elements in arr[L .. R-1].

    # Let's use the property of Cartesian trees.
    # An interval [L, R] has min at L and max at R.
    # This means L is the left-most element in the component, and R is the right-most.
    # Specifically, consider the Cartesian tree built on minimums (Min-Heap property: parent < children, and in-order traversal is the array).
    # In a Min-Cartesian tree, for any node R, its ancestors have smaller values.
    # The left endpoint L must be in the left spine or R itself, such that no element between L and R violates the max condition?
    # Actually, a known algorithm for this:
    # For each R, we maintain valid L's.
    # As R increases, we can maintain the RMQ or use a stack.

    # Let's use the standard stack-based approach for counting pairs (L, R) satisfying min(L..R) = arr[L], max(L..R) = arr[R].
    # We can iterate R from 0 to n-1.
    # Maintain a data structure of valid L's.
    # When we add arr[R], we maintain max stack (monotonically decreasing values from R to left)
    # and min stack (monotonically increasing values from R to left).
    # Actually, min(arr[L..R]) == arr[L] means arr[L] is the first element to its left that is smaller than arr[L]? No,
    # arr[L] is smaller than all arr[L+1 .. R]. This means L must be >= prev_smaller[arr[R]]? No.

    # Let's re-express:
    # For a fixed R, max(arr[L..R]) = arr[R] implies L > prev_greater[R]. (If L <= prev_greater[R], then arr[prev_greater[R]] > arr[R], which is in arr[L..R], violating max = arr[R]).
    # Similarly, min(arr[L..R]) = arr[L] implies R < next_smaller[L]? No, min is arr[L], so no element in arr[L..R] is smaller than arr[L].
    # Thus, for a fixed L, R must be < next_smaller[L].
    # So for a fixed R, L > prev_greater[R].
    # And for a fixed L, R < next_smaller[L].
    # Combining these: prev_greater[R] < L <= R < next_smaller[L].
    # Is this sufficient?
    # If prev_greater[R] < L <= R and R < next_smaller[L], does that guarantee min(arr[L..R]) == arr[L] and max(arr[L..R]) == arr[R]?
    # Let's check:
    # 1. R < next_smaller[L] means arr[L] is smaller than all elements in arr[L+1 .. R]. Thus arr[L] is the minimum of arr[L..R].
    # 2. L > prev_greater[R] means arr[R] is greater than all elements in arr[L .. R-1]. Thus arr[R] is the maximum of arr[L..R].
    # YES! The condition min(arr[L..R]) == arr[L] and max(arr[L..R]) == arr[R]
    # is EXACTLY equivalent to:
    # prev_greater[R] < L <= R  AND  L <= R < next_smaller[L] ? Wait.
    # Let's check the constraints on L and R:
    # For a given R, L must satisfy:
    # 1) L > prev_greater[R]  (so max is arr[R])
    # 2) next_smaller[L] > R  (so min is arr[L])
    # Note: next_smaller[L] is the first index > L such that arr[index] < arr[L].
    # So R < next_smaller[L] is equivalent to: for all k in [L+1, R], arr[k] > arr[L]. Which means arr[L] is the minimum in arr[L..R].
    # Thus, for a fixed R, we need to count how many L in (prev_greater[R], R] satisfy next_smaller[L] > R.

    # This can be efficiently solved using a segment tree or Fenwick tree as we sweep R from 0 to N-1.
    # As we sweep R:
    # We have active L's. When we move to R, new L's become valid. Which L's?
    # Wait, the condition L > prev_greater[R] means when we are at R, the valid range of L is (prev_greater[R], R].
    # Within this range, we need to count how many L have next_smaller[L] > R.
    # Notice that next_smaller[L] is fixed for each L.
    # As R increases, the condition next_smaller[L] > R goes from true to false when R reaches next_smaller[L] - 1.
    # So for a fixed R, we want the number of L in (prev_greater[R], R] such that next_smaller[L] > R.

    # Even better:
    # Instead of sweep-line with segment tree (which is O(N log N)), let's write it cleanly.

    # 1. Compute prev_greater for each R.
    # prev_greater[i] = largest index j < i such al arr[j] > arr[i], or -1 if none.
    # 2. Compute next_smaller for each L.
    # next_smaller[i] = smallest index j > i such that arr[j] < arr[i], or N if none.

    # Arrays:
    prev_g = [-1] * n
    stack = []
    for i in range(n):
        while stack and arr[stack[-1]] < arr[i]:
            stack.pop()
        if stack:
            prev_g[i] = stack[-1]
        stack.append(i)

    next_s = [n] * n
    stack = []
    for i in range(n-1, -1, -1):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        if stack:
            next_s[i] = stack[-1]
        stack.append(i)

    # Now we need to count pairs (L, R) such that:
    # prev_g[R] < L <= R
    # R < next_s[L]  (which is equivalent to next_s[L] > R)

    # We can sweep R from 0 to n-1.
    # At step R, we want to sum over L in (prev_g[R], R] of [next_s[L] > R].
    # This is a range sum query on an array where position L has value (1 if next_s[L] > R else 0).
    # As R increases, the condition next_s[L] > R becomes false when R == next_s[L].
    # So we can use a Fenwick tree (Binary Indexed Tree) representing the active L's where next_s[L] > R.
    # Initially, as we insert L at position L when we process it?
    # Wait, L goes up to R. At step R, L can be any value from prev_g[R] + 1 to R.
    # All these L's are newly available at step R? No, L is just an index <= R.
    # Any L from 0 to R has already been "born" at step L = L.
    # So at step R, we can insert L = R into the Fenwick tree with value (next_s[R] > R, which is always true since next_s[R] > R).
    # Wait, next_s[R] is strictly greater than R because next_s[R] is the *smallest* index > R with smaller value. So next_s[R] > R always.
    # Thus, at step R, we add 1 at position R in our Fenwick tree.
    # And we also need to account for L's that expire?
    # Wait! The condition is next_s[L] > R. As R increases, for a fixed L, when R reaches next_s[L], next_s[L] > R becomes false.
    # So we should remove or disable L when R reaches next_s[L] - 1?
    # Actually, at step R, before or after querying, we can remove all L such that next_s[L] == R?
    # But next_s[L] is the next *smaller*, so arr[next_s[L]] < arr[L].
    # This means next_s[L] is some index > L. When R reaches next_s[L], that L becomes invalid because R >= next_s[L].
    # So at step R, we can:
    # 1. Add L = R to the Fenwick tree (weight 1).
    # 2. Query the sum in range (prev_g[R], R].
    # 3. Remove/disable L's whose next_s[L] == R? Wait, if next_s[L] == R, then L has next_s[L] = R.
    # But wait, L was added when the loop was at index L. At that time, its next_s[L] was some index > L.
    # When the sweep reaches index `x`, any L such that `next_s[L] == x` should have its contribution removed because for R >= x, next_s[L] <= R, so next_s[L] > R is false.
    # So at each step R (from 0 to n-1):
    # - We can maintain which L's have next_s[L] == R, and remove them from the Fenwick tree.
    # Wait, a single L has only one next_s[L]. So at step R = next_s[L], we should remove L from the Fenwick tree.
    # Let's group L's by their next_s value.

    # Let's structure the sweep over R from 0 to n-1:
    # We can pre-bucket L's by their next_s[L] value.
    # `expire_at[x]` = list of L's such that next_s[L] == x.

    expire_at = [[] for _ in range(n + 1)]
    for L in range(n):
        if next_s[L] <= n:
            expire_at[next_s[L]].append(L)

    fenwick = [0] * (n + 2)

    def add(idx, val):
        idx += 1
        while idx <= n + 1:
            fenwick[idx] += val
            idx += idx & (-idx)

    def query(idx):
        # sum from 0 to idx
        idx += 1
        s = 0
        while idx > 0:
            s += fenwick[idx]
            idx -= idx & (-idx)
        return s

    def range_query(l, r):
        if l > r:
            return 0
        return query(r) - query(l - 1)

    total_intervals = 0

    for R in range(n):
        # Remove L's that expire at R (i.e. next_s[L] == R)
        for L in expire_at[R]:
            add(L, -1)

        # Add R to the Fenwick tree (L = R is newly active, and next_s[R] > R is true)
        add(R, 1)

        # Query for L in (prev_g[R], R]
        # range_query takes 0-indexed inclusive bounds: [prev_g[R] + 1, R]
        l_bound = prev_g[R] + 1
        r_bound = R
        if l_bound <= r_bound:
            total_intervals += range_query(l_bound, r_bound)

    return total_intervals

if __name__ == '__main__':
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit(0)
    arr_count = int(input_data[0])
    arr = [int(x) for x in input_data[1:]]
    result = solve(arr)
    print(result)
