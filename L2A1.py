#Tip the waiter

def total_Calc(billAmount, tipPerc):
    total = billAmount*(1 + 0.01*tipPerc)
    total = round(total,2)
    print("Please Pay: $",total)

total_Calc(150,20)
