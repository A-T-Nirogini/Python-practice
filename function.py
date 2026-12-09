# Function to perform addition
def add():
    print("Addition")
    a=input("Enter a number to add: ")
    b=input("Enter another number to add: ")
    c=int(a)+int(b)
    print("The sum of",a,"and",b,"is",c)

def sub():
    print("Subtraction")
    a=input("Enter a number to add: ")
    b=input("Enter another number to add: ")
    c=int(a)-int(b)
    print("The sub of",a,"and",b,"is",c)
    
def mul():
    print("Multiplication")
    a=input("Enter a number to add: ")
    b=input("Enter another number to add: ")
    c=int(a)*int(b)
    print("The mul of",a,"and",b,"is",c)

def div():
    print("Division")
    a=input("Enter a number to add: ")
    b=input("Enter another number to add: ")
    c=int(a)/(int(b))
    print("The div of",a,"and",b,"is",c)

add()
sub()
mul()   
div()