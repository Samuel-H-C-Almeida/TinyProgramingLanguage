


#Main program

#Declaring a list that will store all the lines of our code
programLines = []

#Using the testProgram
with open("testProgram.txt", "r") as program:
    for lines in program.readlines():
        programLines.append(lines.strip())

#This list will store the final program after parsing
program = []

for instruction in programLines:

    if instruction == "":
        continue

    elif instruction.startswith("mostrar"):
        program.append(instruction.split(" ")[0])
        string = instruction.split('"')[1] #Gets the string « that is between quotes
        program.append(string)


#Converting to C
pos = 0
with open("result.c", "w") as cProgram:
    #Still no function handling
    cProgram.write(
"""//Made with (nameOfTheLanguage :P)
#include <stdio.h>

int main()
{
"""
    )

    while pos < len(program):
        if program[pos] == "mostrar":
            cProgram.write(f"\tprintf(\"{program[pos+1]}\");")
            
            pos += 1 #Skips one position because after "mostrar" comes the string
            continue

        #Other functions...

        pos += 1

    cProgram.write("\treturn 0;\n}") #Closing the main func
    
        