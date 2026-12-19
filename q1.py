username=input("Enter your name ")
if username.strip()=="":
    print("Can't be empty")
elif len(username)<5:
    print("Name must be at least 5 characters long")
elif username=="admin":
    print("name cannot be admin")
