#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Print_Reverse()
#    Description:          Accepts one number and prints numbers in reverse order.
#    Input:                One number
#    Output:               Numbers in reverse order
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Print_Reverse():
    No = int(input("Enter number: "))

    for i in range(No, 0, -1):
        print(i, end=" ")


if __name__ == "__main__":
    Print_Reverse()