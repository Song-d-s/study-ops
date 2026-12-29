for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("Setter" if a>max(b,c) else "Tester" if b>c else "Editorialist")
