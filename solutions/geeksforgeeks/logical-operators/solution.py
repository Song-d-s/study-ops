x,y = (input().strip().lower() == "true" for _ in range(2))
print(*(str(v).lower() for v in (x and y, x or y, not x, not y)))
