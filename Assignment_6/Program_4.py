#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts two numbers and returns minimum number using lambda function.
#    Input:                Two numbers
#    Output:               Minimum number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Min = lambda No1, No2: No1 if No1 < No2 else No2

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    print(Min(A, B))


if __name__ == "__main__":
    Display()