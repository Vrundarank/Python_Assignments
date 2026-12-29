#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts two numbers and returns addition using lambda function.
#    Input:                Two numbers
#    Output:               Addition of two numbers
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Add = lambda No1, No2: No1 + No2

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    print(Add(A, B))


if __name__ == "__main__":
    Display()