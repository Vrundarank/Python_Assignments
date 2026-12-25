#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Arithmatic()
#    Description:          Accepts two numbers and performs arithmetic operations.
#    Input:                Two numbers
#    Output:               Addition, Subtraction, Multiplication and Division
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Arithmatic():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    print("Addition:", No1 + No2)
    print("Subtraction:", No1 - No2)
    print("Multiplication:", No1 * No2)

    if No2 != 0:
        print("Division:", No1 / No2)
    else:
        print("Division not possible")


if __name__ == "__main__":
    Arithmatic()