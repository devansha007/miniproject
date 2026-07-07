def create_account():
    name = str(input("Please enter the name of the account holder : "))
    acc_num = str(input("Please enter the account number : "))
    initial_balance = float(input("Please enter the initial deposit : "))
    with open("account.txt","w") as f:
        f.write(f"{name},{acc_num},{initial_balance}")

# create_account()

def display_account():
    with open("account.txt","r") as f:
        a = f.read().split(",")
        print(f"Account Holder Name : {a[0]}")
        print(f"Account Number : {a[1]}")
        print(f"Current Balance : {a[2]}")

# display_account()


def deposit():
    amount = float(input("Please enter the amount to deposit : "))    
    with open("account.txt","r+") as f:
        a = f.read().split(",")
        balance = a[2]
    
        new_bal = float(balance) + amount
        f.seek(0)
        f.write(f"{a[0]},{a[1]},{new_bal}")
        print(f"Amount Deposited : {amount}")
        print(f"New Balance : {new_bal}")

deposit()


