#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Marks_To_Grade()
#    Description:          Accepts marks and displays grade according to given conditions.
#    Input:                Marks
#    Output:               Distinction, First Class, Second Class or Fail
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Marks_To_Grade():
    Marks = int(input("Enter marks: "))

    if Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")


if __name__ == "__main__":
    Marks_To_Grade()