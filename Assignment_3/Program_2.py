#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Digit_Count()
#    Description:          Accepts one number and prints count of digits in that number.
#    Input:                One number
#    Output:               Count of digits
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Digit_Count():
    No = int(input("Enter number: "))
    Count = 0

    while No != 0:
        No = No // 10
        Count = Count + 1

    print(Count)


if __name__ == "__main__":
    Digit_Count()