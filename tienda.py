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

print ("-----Receipt-----")
print ("Customer name: ", name)
print ("Product: ", product)
print ("Subtotal: ", subtotal)
print ("Discounted ammount: ", discount)
print ("Total billed: ", final_total)
