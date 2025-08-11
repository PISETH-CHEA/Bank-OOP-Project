class BalanceException(Exception):
    pass


class BankAccount:
    def __init__(self, intialAmount, accName):
        self.balance = intialAmount
        self.name = accName
        print(f"\nAccount '{self.name}' created.\nBalance = ${self.balance: .2f}")

    def getBalance(self):
        print(f"\nAccount '{self.name}' balance = ${self.balance: .2f}")

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("\nDeposit completed.")
        self.getBalance()

    def viableTransaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceException(
                f"\nSorry, account '{self.name}' only has a balance of ${self.balance: .2f}"
            )

    def withdraw(self, amount):
        try:
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            print("\nWithdraw completed")
            self.getBalance()
        except BalanceException as error:
            print(f"\nWithdraw interrupted: {error}")

    def transfer(self, amount, account):
        try:
            print("\n**********\n\nBeginning Transfer...")
            self.viableTransaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print("\nTransfer completed!\n\n**********")

        except BalanceException as error:
            print(f"\nTransfer interrupted.")
            {error}


class InterestRewardsAcc(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount * 1.05)  # 5percent of interest
        print("\Deposit completed.")
        self.getBalance()


class SavingAcc(InterestRewardsAcc):
    def __init__(self, intialAmount, accName):
        super().__init__(intialAmount, accName)
        self.fee = 5

    def withdraw(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print("\nWithdraw completed")
            self.getBalance()
        except BalanceException as error:
            print(f"\nWithdraw interrupted: {error}")
