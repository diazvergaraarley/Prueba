name = str (input ("Insert Customer name: "))
product = str (input ("Insert the Product name: "))
price = float (input ("Insert the Product Price: "))
quantity = int (input ("Isert the quantity: "))

subtotal = price * quantity

if subtotal >= 50000:
    discount = subtotal * 0.05
else:
    discount = 0

final_total = subtotal - discount

iva = final_total * 0.19

final_total_iva = final_total + iva

print ("-----Receipt-----")
print (f"Customer name: , {name}")
print (f"Product: , {product}")
print (f"Subtotal: , {subtotal:.2f}")
print (f"Discounted ammount: , {discount:.2f}")
print (f"IVA 19%: , {iva:.2f}")
print (f"Total before taxes: , {final_total:.2f}")
print (f"Total Billed: , {final_total_iva:.2f}")