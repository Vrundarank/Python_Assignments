#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts a list of numbers and returns count of even numbers using filter().
#    Input:                List of numbers
#    Output:               Count of even numbers
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Numbers = list(map(int, input("Enter numbers: ").split()))

    Ans = len(list(filter(lambda No: No % 2 == 0, Numbers)))

    print(Ans)


if __name__ == "__main__":
    Display()