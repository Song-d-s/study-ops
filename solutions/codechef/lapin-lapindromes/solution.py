for _ in range(int(input())):
    s=input().strip()
    h=len(s)//2
    print("YES" if sorted(s[:h])==sorted(s[len(s)-h:]) else "NO")
