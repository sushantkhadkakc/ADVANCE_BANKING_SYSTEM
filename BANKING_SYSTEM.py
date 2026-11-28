class bank:
    def __init__(self):
        self.bank_balance=500

    def user_pass(self):
        self.username=input("ENTER YOUR GMAIL \n")
        if "@" not in self.username:
            print("INVAILD USER GMAIL")
            quit()
        else:
            print("USERNAME CREATED SUCESSFULLY\n")
            self.password=input("ENTER YOUR PASSWORD")
            print("ACCOUNT CREATED SUCESSFULLY\n")  
    def info(self):
        self.enter_username=input("\nENTER YOUR USERNAME\n")
        self.enter_passwords=input("\nENTER YOUR PASSWORD\n")
        if(self.enter_username==self.username and self.enter_passwords==self.password):
            while True:
                print("\nWELCOME TO SELF BANK\n")
                print("\n1.DEPSOIT\n")
                print("\n2.WITHDRAW\n")
                print("\n3.INFO\n")
                print("\n4.EXIT\n")
                try:
                    self.enter_choice=int(input("ENTER YOUR CHOICE(1-4)"))
                except ValueError:
                    print("\n INVAILD CHOICE\n")
                    continue    
                if(self.enter_choice==1):
                    try:
                        self.depo=int(input("\nENTER AMOUNT YOU WANT TO DEPSOIT\n"))
                        if(self.depo>0):
                            self.bank_balance+=self.depo
                            print(f"\n{self.depo} HAS BEEN DEPSOIT SUCESSFULLY\n")
                        else:
                            print("\nINVAILD AMOUNT\n")    
                    except ValueError:
                        print("\nINVAILD AMOUNT\n")
                elif(self.enter_choice==2):
                    try:
                        self.withdraw=int(input("\nENTER AMOUNT HOW MUCH YOU WANT TO WITHDRAW\n"))
                        if(self.withdraw>0):
                            if(self.bank_balance>=self.withdraw):
                                self.bank_balance-=self.withdraw
                                print(f"\n{self.withdraw} HAS BEEN WITHDRAW SUCESSFULLY\n")
                            elif(self.bank_balance<self.withdraw):
                                print("\nSORRY YOU DONT HAVE ENOUGH BALANCE\n")
                            else:
                                print("\nINVAILD AMOUNT\n")    
                    except ValueError:
                        print("\nINVAILD AMOUNT\n")
                elif(self.enter_choice==3):
                    print(f"USER NAME:{self.username}")
                    print(f"\n AMOUNT:{self.bank_balance} IN YOUR ACCOUNT \n")             
                elif(self.enter_choice==4):
                    print("\n THANKYOUHH SOO MUCHHH ..\n")
                    break
        else:
            print("WRONG USERNAME OR PASSWORD")               

a=bank()
a.user_pass() 
a.info()             