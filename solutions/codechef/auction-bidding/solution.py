for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("Alice" if a>max(b,c) else "Bob" if b>c else "Charlie")
