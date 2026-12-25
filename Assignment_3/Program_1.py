#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Is_Prime()
#    Description:          Accepts one number and displays whether it is prime or not 
#    Input:                11
#    Output:               11 is prime else not
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Is_Prime():
    No = int(input("Enter number: "))
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")


if __name__ == "__main__":
    Is_Prime()