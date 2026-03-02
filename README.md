Functionalities added:
     Asks:
        -customer's name
        -product's name
        -product's price
        -product's quantity
    Gives:
        -customer's name
        -product's name
        -subtotal ammount
        -discounted ammount
        -total billed ammount

New functionalities, level 2:
    It now calculates iva and gives
        -subtotal before iva
        -total including iva

Corrections applied:
 - reduced the ammount of floating digits to 2 using print (f"...{value:.2f}")