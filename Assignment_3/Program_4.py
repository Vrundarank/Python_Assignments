#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Reverse()
#    Description:          Accepts one number and prints reverse of that number.
#    Input:                One number
#    Output:               Reverse of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Reverse():
    No = int(input("Enter number: "))
    Rev = 0

    while No != 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    print(Rev)


if __name__ == "__main__":
    Reverse()