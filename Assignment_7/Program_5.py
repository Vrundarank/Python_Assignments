#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts a list of numbers and returns maximum element using reduce().
#    Input:                List of numbers
#    Output:               Maximum element
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


from functools import reduce


def Display():
    Numbers = list(map(int, input("Enter numbers: ").split()))

    Ans = reduce(lambda No1, No2: No1 if No1 > No2 else No2, Numbers)

    print(Ans)


if __name__ == "__main__":
    Display()