a,b,c=map(int,input().split())
print("PASS" if min(a,b,c)>=35 and a+b+c>=120 else "FAIL")
