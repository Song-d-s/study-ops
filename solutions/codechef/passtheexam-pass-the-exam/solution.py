for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("PASS" if min(a,b,c)>=10 and a+b+c>=100 else "FAIL")
