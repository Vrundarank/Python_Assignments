#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Factor()
#    Description:          Accepts one number and prints its factors.
#    Input:                One number
#    Output:               Factors of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Factor():
    No = int(input("Enter number: "))

    for i in range(1, No + 1):
        if No % i == 0:
            print(i, end=" ")


if __name__ == "__main__":
    Factor()