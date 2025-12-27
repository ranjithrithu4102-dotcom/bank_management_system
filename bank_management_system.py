class Bankaccount:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print("amount added successfully!") 

    def withdraw(self,amount):
        if amount > self.balance:
            print("insufficient balance")  
        else:
            self.balance-=amount
            print("amount withdraw successfully!")

    def show_balance(self):
        print("account holder:", self.name)
        print("current balance:",self.balance)


class Bank:
    def __init__(self):
        self.accounts={}

    def create_account(self):
        acc_no=input("enter account number: ")

        if acc_no in self.accounts:
            print("account already exists!")

        name=input("enter account holder name: ")    
        balance=int(input("enter initial balance: "))

        account=Bankaccount(acc_no,name,balance) #object
        self.accounts[acc_no]=account
        print("account created successfully!")

    def deposit_money(self):
        acc_no=input("enter account number: ")    
        if acc_no not in self.accounts:
            print("account not found!")
            return
        amount=int(input("enter amount to deposit: "))
        self.accounts[acc_no].deposit(amount)
        


    def withdraw_money(self):
        acc_no=input("enter account number: ")
        if acc_no not in self.accounts:
            print("account not found")
            return
        
        amount=int(input("enter amount to withdraw: "))
        self.accounts[acc_no].withdraw(amount)

    def check_balance(self):
        acc_no=input("enter account number: ")

        if acc_no not in self.accounts:
            print("account not found!")
            return
        
        self.accounts[acc_no].show_balance()



#--------------- Menu -----------------

bank = Bank() #object

while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            bank.create_account()
        elif choice == "2":
            bank.deposit_money()
        elif choice == "3":
            bank.withdraw_money()
        elif choice == "4":
            bank.check_balance()
        elif choice == "5":
            print("Thank you for using the bank system!")
            break
        else:
            print("Invalid choice! Try again.")






















