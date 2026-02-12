class Mpesa:
    def __init__(self, phone_number, amount):
        self.phone_number = phone_number
        self.amount = amount

    def transaction_info(self):
        return (f"Phone number: {self.phone_number},"
                f" Amount: {self.amount}")

# child classes
class SendMoney(Mpesa):
    def send(self):
        return (f'Sending KES {self.amount} to '
                f'{self.phone_number}')

class WithdrawMoney(Mpesa):
    def withdraw(self):
        return (f'Withdrawing KES {self.amount} from'
                f' agent number {self.phone_number}')

# object - are variables that are used for data manipulation
person = SendMoney(+25476890589, 9000)
person2 =WithdrawMoney(+25476890589, 650)
print(person.send())
print(person.transaction_info())
print(person2.withdraw())
print(person2.transaction_info())