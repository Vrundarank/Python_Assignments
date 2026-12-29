#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and returns True if number is odd otherwise False.
#    Input:                One number
#    Output:               True or False
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Odd = lambda No: No % 2 != 0

    No = int(input("Enter number: "))
    print(Odd(No))


if __name__ == "__main__":
    Display()