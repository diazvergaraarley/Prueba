name = str (input ("Insert Customer name: "))
if name.strip() == "":
   print("Name Mandatory ; can't be empty...")
   exit()

product = str (input ("Insert the Product name: "))
if product.strip() == "":
    print("Invalid product name")
    exit()

try:
    price = float (input ("Insert the Product Price: "))
except ValueError:
    print("Invalid price; must be a number")
    exit()

if price <=0:
    print("Invalid ammount; can't be 0 or less")
    exit()

try:
    quantity = int (input ("Isert the quantity: "))
except ValueError:
    print("Invalid quantity; must be a number")
    exit()
if quantity <= 0:
    print("Invalid quantity; can't be 0 or less")
    exit()

print("Customer Type:")
print("1 → Regular")
print("2 → VIP")
print("3 → Non-subscribed Customer")
Customer_Type = int(input("Select customer type: "))

subtotal = price * quantity


if Customer_Type == 1: # Regular
    discount_rate = 0.05
    customer_label = "Regular"
elif Customer_Type == 2: # VIP
    discount_rate = 0.15 if subtotal > 200000 else 0.10
    customer_label = "VIP"

else:
    discount_rate = 0
    customer_label = "NSC"

discount = subtotal * discount_rate

final_total = subtotal - discount

iva = final_total * 0.19

final_total_iva = final_total + iva
if final_total_iva < 50000:
    purchase_type = "Small Purchase"
elif final_total_iva <= 150000:
    purchase_type = "Medium Purchase"
else:
    purchase_type = "Big Purchase"

def print_receipt(name, customer_label, product, subtotal, discount, iva, final_total, final_total_iva,
                  purchase_type):
     receipt = f"""

-----Receipt-----
Thank you for your Purchase, {name}, you're a {customer_label} customer.
Product: {product}
Subtotal: {subtotal:.2f}
Discounted ammount:{discount:.2f}
IVA 19%:{iva:.2f}
Total before taxes:{final_total:.2f}
Total Billed:{final_total_iva:.2f}
We appreciate your {purchase_type}, please come back soon!!!
"""
     print(receipt)

print_receipt(name, customer_label, product, subtotal, discount, iva, final_total, final_total_iva,
                  purchase_type)
