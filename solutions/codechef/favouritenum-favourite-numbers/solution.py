for _ in range(int(input())):
    n=int(input())
    print("Alice" if n%14==0 else "Bob" if n%18==9 else "Charlie")
