def calculate_total(order_amount, shipping_fee):
    discount =0.15 if order_amount > 200 else 0.05
    total = order_amount+shipping_fee-(order_amount*discount)
    print(f"Order amount: {order_amount}")
    print(f"Shipping fee: {shipping_fee}")
    print(f"Discount: {discount}")
    print(f"Total: {total}")


calculate_total(1000,20)
calculate_total(100,25)
calculate_total(1200,20)