#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Rect_Area()
#    Description:          Accepts length and width of rectangle and prints its area.
#    Input:                Length and Width
#    Output:               Area of rectangle
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Rect_Area():
    Length = float(input("Enter length: "))
    Width = float(input("Enter width: "))

    Area = Length * Width

    print("Area of rectangle:", Area)


if __name__ == "__main__":
    Rect_Area()