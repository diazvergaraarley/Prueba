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
print ("Customer name: ", name)
print ("Product: ", product)
print ("Subtotal: ", subtotal)
print ("Discounted ammount: ", discount)
print ("IVA 19%: ", iva)
print ("Total before taxes: ", final_total)
print ("Total Billed: ", final_total_iva)