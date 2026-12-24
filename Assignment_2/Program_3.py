#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and displays factorial of that number.
#    Input:                One number
#    Output:               Factorial of that number
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print(Fact)


if __name__ == "__main__":
    Display()