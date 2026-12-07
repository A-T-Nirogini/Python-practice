#fuction to find even or odd number
def findevenorodd(x):
    if(x%2==0):
        print(x,"is an even number.")
    else:
        print(x,"is an odd number.")

findevenorodd(int(input("Enter the number:")))