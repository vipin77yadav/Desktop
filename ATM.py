'''
balance=10000
while True:
    print("1.deposite")
    print("2.withdraw") 
    print("3.check balance")
    print("4.exit")
    choice=int(input("enter your choice"))
    if choice==1:
        deposit=int(input("enter the amount to be deposited"))
        balance=balance+deposit

    elif choice==2:
        withd=int(input("enter the amount to be withdraw"))
        if withd<=balance:
            balance-=withd
        else:
            print("insufficient balance")
    elif choice==3:
        print("balance amount=",balance)
    elif choice==4:
        break
    else:
        print("wrong choice")
    '''


balance = 10000

while True:
    print("\n----- ATM MENU -----")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Balance:", balance)

    elif choice == 2:
        amount = float(input("Enter deposit amount: "))
        balance += amount
        print("Amount deposited successfully.")
        print("New Balance:", balance)

    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= balance:
            balance -= amount
            print("Withdrawal successful.")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance.")

    elif choice == 4:
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid Choice")
