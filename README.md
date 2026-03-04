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

 Functionalities, level 3:
    It now asks for the customer type: discriminates whether the customer is either "VIP" or "REGULAR"
    When customer type identified "REGULAR":
        -gives 5% discount 
    When customer type identified "VIP": 
        - gives 10% discount if subtotal is lower than $200.000
        - gives 15% discount if subtotal is equal or higher than $200.000

Functionalities, level 4:
    Now the cashier machine makes validations over:
        - customer name
        - product name
        - product price
        - product quantity
    so that:
        -when a wrong value is entered (blank inputs or letters where a number should be), code prompts an error message indicating either if it's empty or the value is invalid. 

Functionalities, level 5:
    A feature was added to identify now when a purchase is:
        - Small
        - Medium
        - Big
    The final message was modified to print on the receipt the following format:
        Thank you for your purchase, (customer name), you're a (customer type)
    And, inserted an appreciation message on the last line.

Modifications:
    Changed the print receipt section to include all the receipt inside of a defined function wit a single print. 