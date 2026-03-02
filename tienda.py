name = str (input ("Insert Customer name: "))
product = str (input ("Insert the Product name: "))
price = float (input ("Insert the Product Price: "))
quantity = int (input ("Isert the quantity: "))
print("Customer Type:")
print("1 → Regular")
print("2 → VIP")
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
    customer_label = "Unknown"

discount = subtotal * discount_rate

final_total = subtotal - discount

iva = final_total * 0.19

final_total_iva = final_total + iva

print ("-----Receipt-----")
print (f"Customer Type: {customer_label}")
print (f"Customer name: , {name}")
print (f"Product: , {product}")
print (f"Subtotal: , {subtotal:.2f}")
print (f"Discounted ammount: , {discount:.2f}")
print (f"IVA 19%: , {iva:.2f}")
print (f"Total before taxes: , {final_total:.2f}")
print (f"Total Billed: , {final_total_iva:.2f}")