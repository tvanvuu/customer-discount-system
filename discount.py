def calculate_discount(total_order_before, order_amount):
    if total_order_before >= 50000000:
        return 0.1
    if total_order_before + order_amount >= 50000000:
        return 0.1  
    return 0.0