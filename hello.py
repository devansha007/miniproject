a=int(input("enter the number a: "))
b=int(input("enter the number b: "))
c=int(input("enter the number c: "))

# a is the greatest number
if(b>a and a>c) or (c>a and a>b):
    print("a is the second graetest")
if(a>b and b>c) or (c>b and b>a):
    print("b is the secondn graetest")
if(a>c and c>b) or (b>c and c>a):
    print("c is the second       graetest")