class Product:
    name = ""
    price =0.0
    quantity = 0
    location = ""

#konstruktor megadasa, mindig self-el, két alávonassal
    def __init__(self, name="", price=0.0, quantity=0, location=""):
        self.name= name
        self.price = price
        self.quantity =quantity
        self.location=location

    def apply_discount(self, discount_percentage):
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount

    def is_in_stock(self):
         return self.quantity>0
    
    def restock(self, additional_quantity):
        self.quantity += additional_quantity    


white_tea=Product()
white_tea.name="White Tea"
white_tea.price=123.5
white_tea.quantity=50
white_tea.location="Store A"
white_tea.weight = 0.5 #uj weight attributomot ad hozza


print(f"Product name: {white_tea.name}")


black_tea = Product("Black Tea", 133.5, 5 )
black_tea.apply_discount(10)
print(f"Product name: {black_tea.name}")



green_tea = Product("Green Tea", 133.5 )

if not green_tea.is_in_stock():
    green_tea.restock(20)

print(f"Updated stock {green_tea.quantity}")