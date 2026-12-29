#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts two numbers and returns multiplication using lambda function.
#    Input:                Two numbers
#    Output:               Multiplication of two numbers
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Multiply = lambda No1, No2: No1 * No2

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    print(Multiply(A, B))


if __name__ == "__main__":
    Display()