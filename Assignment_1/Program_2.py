#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          ChkGreater()
#    Description:          Accepts two numbers and prints the greater number.
#    Input:                Two numbers
#    Output:               Greater number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:
        print(No2, "is greater")
    else:
        print("Both numbers are equal")


if __name__ == "__main__":
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    ChkGreater(A, B)