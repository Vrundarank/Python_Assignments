#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and displays cube of that number.
#    Input:                One number
#    Output:               Cube of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))
    Ans = No * No * No

    print(Ans)


if __name__ == "__main__":
    Display()