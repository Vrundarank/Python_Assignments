#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Is_Binary_Equivalent()
#    Description:          Accepts one number and prints its binary equivalent.
#    Input:                One number
#    Output:               Binary equivalent of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Is_Binary_Equivalent():
    No = int(input("Enter number: "))

    Ans = bin(No)

    print(Ans[2:])


if __name__ == "__main__":
    Is_Binary_Equivalent()