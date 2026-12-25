#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Circle_Area()
#    Description:          Accepts radius of circle and prints its area.
#    Input:                Radius of circle
#    Output:               Area of circle
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Circle_Area():
    Radius = float(input("Enter radius: "))

    Area = 3.14 * Radius * Radius

    print("Area of circle:", Area)


if __name__ == "__main__":
    Circle_Area()