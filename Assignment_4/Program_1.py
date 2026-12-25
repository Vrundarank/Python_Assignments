#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#    Method Name:          Vowel_Or_Consonant()
#    Description:          Accepts one character and checks whether it is vowel or consonant.
#    Input:                One character
#    Output:               Vowel or Consonant
#    Author:               Vrundarank Shivaji Parite
#    Date:                 25/12/26
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def Vowel_Or_Consonant():
    Ch = input("Enter character: ")

    if Ch in "aeiouAEIOU":
        print(Ch,"is Vowel")
    else:
        print(Ch,"is Consonant")


if __name__ == "__main__":
    Vowel_Or_Consonant()