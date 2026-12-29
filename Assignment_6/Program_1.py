#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and returns square of that number using lambda function.
#    Input:                One number
#    Output:               Square of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Square = lambda No: No * No

    No = int(input("Enter number: "))
    print(Square(No))


if __name__ == "__main__":
    Display()