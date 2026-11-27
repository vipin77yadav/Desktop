password=("python123")
for i in range (1,4):
    passw=input("enter the password:")
    if passw==password:
        print("access granted and you can use the ATM")  
        break
    else:
        print("access denied")
        if i==3:
            print("you have entered the wrong password 3 times and your account is blocked")

        
