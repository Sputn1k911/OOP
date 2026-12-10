rates = {
   "KGS": 1,
   "USD": 89,
   "EUR": 96,
   "RUB": 1.2
}
class Money:
    def __init__(self, ammount , currency):
        self.ammount = ammount
        self.currency = currency
    def convert_to_kgs(self, ammount, currency):
        self.ammount *= rates[self.currency]
    def __add__(self, other):
        return self.ammount.convert_to_kgs() + other.ammount.convert_to_kgs

money1 = Money(25, "USD")
money2 = Money(25, "EUR")
# я подзабил чет
