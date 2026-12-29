#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and returns True if divisible by 5.
#    Input:                One number
#    Output:               True or False
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Check = lambda No: No % 5 == 0

    No = int(input("Enter number: "))
    print(Check(No))


if __name__ == "__main__":
    Display()