#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Display()
#    Description:          Accepts one number and checks whether it is divisible by 3 and 5.
#    Input:                One number
#    Output:               Divisibility by 3 and 5
#    Author:               Vrundarank Shivaji Parite
#    Date:                 24/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Display():
    No = int(input("Enter number: "))

    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")


if __name__ == "__main__":
    Display()