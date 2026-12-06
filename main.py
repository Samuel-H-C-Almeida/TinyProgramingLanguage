
#Var handling functions
def verifyVarTypeOrValue(program, pos): #Returns the type(and value if its already assign) of the variable
    valueOrType = program[pos+3]

    #Check if it was declared the type of the variable
    if valueOrType == "numero" and program[pos+4] == "inteiro": #Format: definir x como numero inteiro/real
        return "int", None

    elif valueOrType == "numero" and program[pos+4] == "real":
        return "float", None

    elif valueOrType == "texto" or valueOrType == "caracter":
        return "char", None

    #Check if it was declared the value of the variable
    try:
        value = int(valueOrType)
        return "int", value
    except:
        try:
            value = float(valueOrType)
            return "float", value
        except:
            value = valueOrType
            return "char", value

def isVarDeclared(varName, varsDeclared):
    for var in varsDeclared:
        if varName == var:
            return True
    return False

def getVarTypePos(varsDeclared, var): #Returns the position of the type of variable 
    for pos in range(len(varsDeclared)):
        if varsDeclared[pos] == var:
            return pos
    return -1
#End of var handling functions

#Main program

#Declaring a list that will store all the lines of our code
programLines = []

#Lists that will store all the variables declared and their type
varsDeclared = []
varsTypes = []

#Using the testProgram
with open("testProgram.txt", "r") as program:
    for lines in program.readlines():
        programLines.append(lines.strip())

#This list will store the final program after parsing
program = []

for instruction in programLines:

    if instruction.strip() == "":
        continue

    elif instruction.startswith("mostrar"):
        program.append(instruction.split(" ")[0])
        string = instruction.split('"')[1] #Gets the string that is between quotes
        program.append(string)

    elif instruction.startswith("declarar"):
        parts = instruction.split(" ")
        for part in parts:
            program.append(part)

    elif instruction.startswith("ler"):
        var = instruction.split(" ")[1]
        program.append(instruction.split(" ")[0])
        program.append(var)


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
            cProgram.write(f"\n\tprintf(\"{program[pos+1]}\");")
            
            pos += 1 #Skips one position because after "mostrar" comes the string

        elif program[pos] == "declarar": #Format: declara x como 3
                                                #keyword, varName, ..., value/type
            varName = program[pos+1]

            varType, varValue = verifyVarTypeOrValue(program, pos)

            if varValue is None:
                if isVarDeclared(varName, varsDeclared):
                    pos += 4
                    continue
                else:
                    varsDeclared.append(varName)
                    varsTypes.append(varType)
                    cProgram.write(f"\n\t{varType} {varName};")
                    pos += 4
                    
            else:
                if isVarDeclared(varName, varsDeclared):
                    cProgram.write(f"\n\t{varName} = {varValue};")
                    pos += 3
                    continue
                else:   
                    varsDeclared.append(varName)
                    varsTypes.append(varType)
                    cProgram.write(f"\n\t{varType} {varName} = {varValue};")
                    pos += 3

            continue

        elif program[pos] == "ler":

            if isVarDeclared(program[pos+1], varsDeclared):
                varTypePos = getVarTypePos(varsDeclared, program[pos+1])

                if varTypePos == -1:
                    pos += 1
                    continue

                varType = varsTypes[varTypePos]

                if varType == "int":
                    cProgram.write(f"\n\tscanf(\"%d\", &{program[pos+1]});")

                elif varType == "float":
                    cProgram.write(f"\n\tscanf(\"%f\", &{program[pos+1]});")

                elif varType == "char":
                    cProgram.write(f"\n\tscanf(\"%c\", &{program[pos+1]});")

                pos += 1

        #Other functions...

        pos += 1

    cProgram.write("\n\treturn 0;\n}") #Closing the main func
    
        