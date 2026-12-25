#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Sum_Of_Digits()
#    Description:          Accepts one number and prints sum of its digits.
#    Input:                One number
#    Output:               Sum of digits
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Sum_Of_Digits():
    No = int(input("Enter number: "))
    Sum = 0

    while No != 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    print(Sum)


if __name__ == "__main__":
    Sum_Of_Digits()