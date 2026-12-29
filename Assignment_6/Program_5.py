#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and returns True if number is even otherwise False.
#    Input:                One number
#    Output:               True or False
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Even = lambda No: No % 2 == 0

    No = int(input("Enter number: "))
    print(Even(No))


if __name__ == "__main__":
    Display()