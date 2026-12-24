#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and displays sum of first N natural numbers.
#    Input:                One number
#    Output:               Sum of first N natural numbers
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    print(Sum)


if __name__ == "__main__":
    Display()