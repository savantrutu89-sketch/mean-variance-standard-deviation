class Restaurant:
    def __init__(self):
        self.name = "ABC Restaurant"
        self.menu = {"Pizza": 230, "Burger": 120, "Fries": 80, "Maggie": 70}
    def show_menu(self):
        print("\n========== RESTAURANT MENU ==========")
        print("{:<15} {:>10}".format("ITEM", "PRICE"))
        print("-------------------------------------")
        for item, price in self.menu.items():
            print("{:<15} {:>10}".format(item, price))
        print("=====================================\n")
class Order(Restaurant):
    def __init__(self, cname):
        super().__init__()
        self.cname = cname
        self.olist = {}
        self.total = 0
    def add_item(self, item_name, qty):
        self.olist[item_name] = self.olist.get(item_name, 0) + qty
 def generate_bill(self):
        print("\n========== FINAL BILL ==========")
        print(f"Customer Name : {self.cname}")
        print("{:<15} {:>5} {:>10}".format("Item", "Qty", "Amount"))
        for item, qty in self.olist.items():
            amount = self.menu[item] * qty
            print("{:<15} {:>5} {:>10}".format(item, qty, amount))
            self.total += amount
        gst = self.total * 0.05
        print(f"Subtotal      : {self.total}")
        print(f"GST (5%)      : {gst}")
      print(f"Total Amount  : {self.total + gst}\n")
cname = input("Enter your name: ")
obj = Order(cname)
ch = "y"
while ch.lower() == "y":
    obj.show_menu()
    item = input("Enter item (Pizza/Burger/Fries/Maggie): ").title()
    qty = int(input("Enter quantity: "))
    if item in obj.menu:
        obj.add_item(item, qty)
    else:
        print("Item not found! Please choose from menu.")
    ch = input("Do you want to order more? (y/n): ")
obj.generate_bill()
