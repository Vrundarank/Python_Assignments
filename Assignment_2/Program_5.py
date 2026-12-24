#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and displays all odd numbers till that number.
#    Input:                One number
#    Output:               All odd numbers till that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))

    for i in range(1, No + 1, 2):
        print(i, end = " ")


if __name__ == "__main__":
    Display()