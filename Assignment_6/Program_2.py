#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and returns cube of that number using lambda function.
#    Input:                One number
#    Output:               Cube of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Cube = lambda No: No * No * No

    No = int(input("Enter number: "))
    print(Cube(No))


if __name__ == "__main__":
    Display()