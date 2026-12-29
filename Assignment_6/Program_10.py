#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts three numbers and returns largest number using lambda function.
#    Input:                Three numbers
#    Output:               Largest number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Max = lambda No1, No2, No3: max(No1, No2, No3)

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))
    C = int(input("Enter third number: "))

    print(Max(A, B, C))


if __name__ == "__main__":
    Display()