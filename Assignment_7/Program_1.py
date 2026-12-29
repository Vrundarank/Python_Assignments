#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts a list of numbers and returns square of each number using map().
#    Input:                List of numbers
#    Output:               List of squares
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Numbers = list(map(int, input("Enter numbers: ").split()))

    Ans = list(map(lambda No: No * No, Numbers))

    print(Ans)


if __name__ == "__main__":
    Display()