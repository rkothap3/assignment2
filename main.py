import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()




def main():
    choice = input("What size sandwich would you like? (small/medium/large): ")
    if choice not in recipes:
        print("Invalid selection")
    else:
        sandwich = recipes[choice]
        ingredients = sandwich["ingredients"]
        cost = sandwich["cost"]
        if sandwich_maker_instance.check_resources(ingredients):
            money = cashier_instance.process_coins()
            if cashier_instance.transaction_result(money, cost):
                sandwich_maker_instance.make_sandwich(choice, ingredients)
                print("Enjoy!")

if __name__=="__main__":
    main()
