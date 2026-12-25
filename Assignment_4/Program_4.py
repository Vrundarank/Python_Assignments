#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Nums_From_One()
#    Description:          Accepts one number and prints numbers starting from 1 till that number.
#    Input:                One number
#    Output:               Numbers starting from 1 till given number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Nums_From_One():
    No = int(input("Enter number: "))

    for i in range(1, No + 1):
        print(i, end=" ")


if __name__ == "__main__":
    Nums_From_One()