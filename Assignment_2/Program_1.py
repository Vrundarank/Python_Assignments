#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and displays its multiplication table.
#    Input:                One number
#    Output:               Multiplication table of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))

    for i in range(1, 11):
        print(No * i, end = " ")


if __name__ == "__main__":
    Display()