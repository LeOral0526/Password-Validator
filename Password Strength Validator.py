def Pword():
    Pswrd = input("Enter a password: ")
    while (Pswrd == ""):
        Pswrd = input("Please enter a password to continue: ")
    return Pswrd
        
def CharLen(Pswrd):
    if (len(Pswrd) >=10):
        return True
    
def CapLet(Pswrd):
    return any(x.isupper() for x in Pswrd)
    

def SpecChar(Pswrd):
    SpecialChars = "!@#$%^&*()-_=+<>?"
    return any(x in SpecialChars for x in Pswrd)
    

def ConfirmPass(Pswrd):
    Confirm = input("Please repeat your password! ")
    if Confirm == Pswrd:
        print("Congrats, your password is successful")
    elif (Confirm != Pswrd):
        print("Sorry, your password doesn't match! Please enter it again")

def ValidPass(Pswrd):
    HasCap = any(x.isupper() for x in Pswrd)
    HasSpec = any(x in "!@#$%^&*()-_=+<>?" for x in Pswrd)

    return HasCap and HasSpec

def main():

    Pswrd = Pword()

    while not CharLen(Pswrd):
        print("Password must be at least 10 characters!")
        Pswrd = Pword()

    while not CapLet(Pswrd):
        print("Password must contain at least 1 capital letter!")
        Pswrd = Pword()

    while not SpecChar(Pswrd):
        print("Password must contain at least 1 special character! Accepted special characters include: !@#$%^&*()-_=+<>?")
        Pswrd = Pword()

    ConfirmPass(Pswrd)

if (__name__== "__main__"):
    main()
