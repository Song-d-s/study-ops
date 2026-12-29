a=int(input())
b=int(input())
optr=int(input())
print({1:a+b,2:a-b,3:a*b}.get(optr,"Invalid Input"))
