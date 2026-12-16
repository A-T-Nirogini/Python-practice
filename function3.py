#check username and password correct or not
username="Nirogini"
password=123

def validate(a,b):
    if(username==a and password==b):
        return True
    else:
        return False

a=input("Enter username:")
b=int(input("Enter password:"))

print(validate(a,b))
