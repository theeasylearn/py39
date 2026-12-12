class Account:
    def __init__(self,name,acctype,balance):
        #create public instance variable
        self.name = name 
        self.acctype = acctype

        #create private instance variable()
        self.__balance = balance
    def display(self):
        print("Name ",self.name)
        print("Account type ",self.acctype)
        print("Balance ", self.__balance)


#create account class object
acc = Account("Patel Ankit",'Current',12500000)
acc.display()

#change public instance variable
acc.name = "Jiya Patel"
acc.acctype = "saving"

#try to change private instance variable
acc.__balance = 9999999999 #will be ignored

acc.display()