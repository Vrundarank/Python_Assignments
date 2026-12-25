#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Palindrome()
#    Description:          Accepts one number and checks whether it is palindrome or not.
#    Input:                One number
#    Output:               Palindrome or Not Palindrome
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Palindrome():
    No = int(input("Enter number: "))
    Temp = No
    Rev = 0

    while No != 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    if Temp == Rev:
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    Palindrome()