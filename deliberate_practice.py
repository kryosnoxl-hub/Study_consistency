class Restaurant:
    """The Framework for a international grade restaurant."""

    def __init__(self, name, cuisine, location, grade):

        """The basic framework for a restaurant."""

        
        self.name = name
        self.cuisine = cuisine
        self.location = location
        self.grade = grade
        self.cus_order_list = []

    def menu(self, menu_items):
        """Available menu."""
        self.menu_items = menu_items
        self.menu_items_lowercase = [item.lower() for item in menu_items]
        print("\nAvailable Menu are:")
        for item in self.menu_items:
            print(f"-{item.title()}")
    def order(self):
        """Customer Orders."""
        
        while True:
            cus_order = input("Enter your order (Enter 'done' when you finish.)")
            if cus_order.lower().strip() == 'done':
                if self.cus_order_list:
                    print("Your order list is ")
                    for food in self.cus_order_list:
                        print(f"-{food.title()}")
                else:
                    print("Please make sure you took order!")
                break
            elif cus_order.lower() not in self.menu_items_lowercase:
                print(f"We currently run out of {cus_order}, please enjoy another delicious meals!")
                continue
            else:
                print(f"Adding {cus_order.title()}")
                self.cus_order_list.append(cus_order)
my_shop = Restaurant('Kyaw Royal', 'Myanmar Traditional Meal', 'Nay Pyi Taw', '4 stars')

print(f"\nWe opened a new restaurant called {my_shop.name.title()} which is located in {my_shop.location.title()}.")

print(f"\n{my_shop.name.title()} is a {my_shop.grade} restaurant! and many {my_shop.cuisine.title()} are available here!")

available = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
my_shop.menu(available)
my_shop.order()