#Vishal goes out to buy some household items and the total bill was 2.50$. He did not have change so he paid 4$. So, now he wants to calculate the shopkeeper should return to him.

def change(product_amt, amount_paid):
    return amount_paid-product_amt

product_amt = float(input("Please enter the amount of the product: "))
amount_paid = float(input("Enter the amount given to shopkeer: "))

returned_amount = change(product_amt, amount_paid)
print("The change you recieve from shopkeeper is: ", returned_amount)