#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Perfect_Num()
#    Description:          Accepts one number and checks whether it is perfect number or not.
#    Input:                One number
#    Output:               Perfect Number or Not Perfect Number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Perfect_Num():
    No = int(input("Enter number: "))
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No and No > 0:
        print("Perfect Number")
    else:
        print("Not Perfect Number")


if __name__ == "__main__":
    Perfect_Num()