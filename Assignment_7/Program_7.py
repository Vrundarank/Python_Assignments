#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts a list of strings and returns strings having length greater than 5.
#    Input:                List of strings
#    Output:               Strings having length greater than 5
#    Author:               Vrundarank Shivaji Parite
#    Date:                 29/12/2026
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    Strings = input("Enter strings: ").split()

    Ans = list(filter(lambda Str: len(Str) > 5, Strings))

    print(Ans)


if __name__ == "__main__":
    Display()