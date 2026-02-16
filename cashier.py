class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        print("Please insert coins")
        quarters = int(input("Quarters: "))
        dimes = int(input("Dimes: "))
        nickels = int(input("Nickels: "))
        pennies = int(input("Pennies: "))

        total = (quarters *.25) + (dimes *.10) + (nickels *.05) + (pennies*.01)
        return total

    def transaction_result(self, coins, cost):
        if coins >= cost:
            return True
        else:
            print("Insufficient money")
            return False
