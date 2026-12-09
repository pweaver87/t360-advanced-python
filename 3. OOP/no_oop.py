products = [
    {"Name": "White Tea","Price": 123.5,"Quantity":50},
    {"Name": "Black Tea","Price": 133.5,"Quantity":5},
    {"Name": "Green Tea","Price": 140.2,"Quantity":15},
]


def is_in_stock(product):
    return product["Quantity"] > 0

def apply_discount(product, discount_percentage):
    discount_amount = product["Price"] * (discount_percentage / 100)
    product["Price"] -= discount_amount
    return product

def restock(product, additional_quantity):
    product["Quantity"] += additional_quantity

apply_discount(products[1],10)
print(products[1])