#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts a list of numbers and returns numbers divisible by 3 and 5.
#    Input:                List of numbers
#    Output:               Numbers divisible by 3 and 5
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Numbers = list(map(int, input("Enter numbers: ").split()))

    Ans = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Numbers))

    print(Ans)


if __name__ == "__main__":
    Display()