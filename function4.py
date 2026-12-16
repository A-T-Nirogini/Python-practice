#function that get a,b,c then calculate (a+b)*c
a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=int(input("Enter c:"))

def addd(a,b):
    return a+b

d=addd(a,b)
print(d*c)