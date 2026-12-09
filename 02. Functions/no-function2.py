order_amount=1000
shipping_fee=20
discount =0.15 if order_amount > 200 else 0.05
total = order_amount+shipping_fee-(order_amount*discount)

print(f"Order amount: {order_amount}")
print(f"Shipping fee: {shipping_fee}")
print(f"Discount: {discount}")
print(f"Total: {total}")


order_amount=100
shipping_fee=25
discount =0.15 if order_amount > 200 else 0.05
total = order_amount+shipping_fee-(order_amount*discount)

print(f"Order amount: {order_amount}")
print(f"Shipping fee: {shipping_fee}")
print(f"Discount: {discount}")
print(f"Total: {total}")

order_amount=1200
shipping_fee=20
discount =0.15 if order_amount > 200 else 0.05
total = order_amount+shipping_fee-(order_amount*discount)

print(f"Order amount: {order_amount}")
print(f"Shipping fee: {shipping_fee}")
print(f"Discount: {discount}")
print(f"Total: {total}")