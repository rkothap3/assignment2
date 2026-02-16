class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        print("Please insert coins")
        quarters = int(input("Quarters: "))
        dimes = int(input("Dimes: "))
        nickels = int(input("Nickels: "))
        pennies = int(input("Pennies: "))

        total = (quarters *.25) + (dimes *.10) + (nickels *.05) + (pennies*.01)
        return total

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if coins >= cost:
            return True
        else:
            print("Insufficient money")
            return False
