selling_price = float(input("Enter the selling price"))
purchase_price = float(input("Enter the purchase price"))

def profit():
    return selling_price - purchase_price
result = profit()
profit()
print("Return:", result)