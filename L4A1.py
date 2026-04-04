#Value Error

try:
    num = int(input("Enter a  number: "))
    print("The number enetered is: ",num)

except ValueError as ex:
    print("Exception!!!", ex)
