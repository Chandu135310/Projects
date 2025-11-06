## Creating table
#Accounts_table={account: password}
#users_table={account:[amount,Name,email]}

accounts_table={1234:456,
                1235:457}

users_table={1234:[1000,'nithish','kotagirinithish@gmail.com'],
             1235:[500,'shiva','shiva@gmail.com']}

#functions
#login function
def login(username:int,password:int):
    #checking the account number is exist in accounts table or not
    if username in accounts_table:

        if password==accounts_table[username]:
            print("login successfull")
            return True
        else:
            print("Check with credentials")
            return False
    else:
        print("User not found")
        return False

    #withdraw function defination
def withdraw(account:int,withdraw_amount:int):
    #checking account in users table
    if account in users_table:
        amount=users_table[account][0]
        #checking amount is sufficent or not
        if amount >= withdraw_amount:
            users_table[account][0]-= withdraw_amount
            print(f"{withdraw_amount}withdraw sucessfull and \
                  current balance is:{users_table[account][0]}")
        else:
            print("Insufficient amount in your account")
    else:
        print("User not found")
             

    #deposit function defination
def deposit(account:int,deposit_amount:int):
        #checking account in user table
    if account in users_table:
        #validating amount
        if deposit_amount>0:
            users_table[account][0]+= deposit_amount
            print(f"{deposit_amount}deposit sucessfull and \
                  current balance is:{users_table[account][0]}")
        else:
            print("check with your deposit amount") 
    else:
        print("User not found")

    #transfer function defination
def transfer(sender:int,reciever:int,transfer_amount:int):
    if sender in users_table:
        amount=users_table[sender][0]
        if reciever in users_table:

        #checking amount is sufficent or not
            if amount>=transfer_amount:
                users_table[sender][0]-= transfer_amount
                users_table[reciever][0]+= transfer_amount
                print(f"{transfer_amount}Transfer sucessfull and \
                  current balance is:{users_table[sender][0]}")
            else:
                print("Insufficient amount in your account") 
        else:
            print("reciever account not found")
    else:
        print("User not found")

    #ministatement function defination
def ministatement(account:int):
    print("ministatement page development under processing")
def balanceEnquiry(account:int):
    if account in users_table:
        print(f"Current balance is:{users_table[account][0]}")
    else:
        print("User not found")

    #logout function defination
def logout():
    print("logout successfully")
    exit()






#main
if __name__=="__main__":

    print("Welcome to Codegnan Bank Application")
    username=int(input("Enter your account number:"))
    password=int(input("Enter your password:"))
    login_val=login(username=username,password=password)
    while login_val:
        operations=("1.withdraw \n",
                    "2.deposit \n",
                    "3.transfer \n",
                    "4.mini statement \n",
                    "5.balance Enquiry \n",
                    "6.logout \n",
                    )
        print(operations)
        choice=int(input("Select your opperation:"))
        if choice==1:
            amount=int(input("Enter your withdraw amount:"))
            withdraw(account=username,withdraw_amount=amount)

        elif choice==2:
            amount=int(input("Enter your deposit amount:"))
            deposit(account=username,deposit_amount=amount)
        
        elif choice==3:
            account=int(input("Enter reciever acount number:"))
            amount=int(input("Enter your transfer amount:"))
            transfer(sender=username,reciever=account,transfer_amount=amount)

        elif choice==4:
            ministatement(account=username)
        elif choice==5:
            balanceEnquiry(account=username)
        elif choice==6:
            logout()
        else:
            print("Select your opperation in between 1 - 6")
