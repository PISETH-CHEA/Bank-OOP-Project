from bank_account import *

Saving = BankAccount(1000, "Saving")
Checking = BankAccount(2000, "Checking")

Saving.getBalance()
Checking.getBalance()

Saving.deposit(500)

Checking.withdraw(1000)

Saving.transfer(100000, Checking)
Saving.transfer(10, Checking)

Jim = InterestRewardsAcc(1000, "Jim")
Jim.getBalance()
Jim.deposit(100)
Jim.transfer(100, Saving)

Blaze = SavingAcc(1000, "Blaze")
Blaze.getBalance()
Blaze.deposit(100)

Blaze.transfer(10000, Saving)
Blaze.transfer(100, Saving)
