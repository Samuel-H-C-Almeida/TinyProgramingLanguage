#A list of dicts that will store all the declared variables with their datatype
declaredVars = []

"""
variable = {
    "name": None,
    "type": None,
    "value": None
}"""

def getVarPos(var):
    global declaredVars
    
    for pos in range(len(declaredVars)):
        if declaredVars[pos]["name"] == var:
            return pos

def isVarDeclared(var):
    global declaredVars

    for pos in range(len(declaredVars)):
        if declaredVars[pos]["name"] == var:
            return True
    return False

def verifyVarTypeOrValue(program, pos):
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

def isAVar(value):
    try:
        float(value)
        return 1
    except:
        return -1

def convert(program):
    global declaredVars

    with open("result.c", "w") as cFile:

        #Can only use main function
        cFile.write("""//Made with TTM(Type-To-Make) language :D
#include <stdio.h>
        
int main()
{""")
        pos = 0 #positionf of the program list

        while pos < len(program):

            if program[pos] == "mostrar": #printf
                if program[pos + 1].startswith('"'): #the message is a string
                    message = program[pos + 1]
                    cFile.write(f"\n\tprintf({message});") #Message already has quotes
                  
                
                else: #The message is a variable
                    var = program[pos + 1]

                    if isVarDeclared(var):
                        varListPos = getVarPos(var)
                        varName = declaredVars[varListPos]["name"]
                        varType = declaredVars[varListPos]["type"]   

                        if varType == "int":
                            cFile.write(f"\n\tprintf(\"%d\", {varName});")

                        elif varType == "float":
                            cFile.write(f"\n\tprintf(\"%f\", {varName});")

                        elif varType == "char":
                            cFile.write(f"\n\tprintf(\"%c\", {varName});")

                        
                    else:
                        pos += 1 #just skips that

            elif program[pos] == "ler": #scanf
                var = program[pos + 1]

                if isVarDeclared(var):
                    varListPos = getVarPos(var)
                    varType = declaredVars[varListPos]["type"]
                    varName = declaredVars[varListPos]["name"]

                    if varType == "int":
                        cFile.write(f"\n\tscanf(\"%d\", &{varName});")

                    elif varType == "float":
                        cFile.write(f"\n\tscanf(\"%f\", &{varName});")

                    elif varType == "char":
                        cFile.write(f"\n\tscanf(\"%c\", &{varName});")

                    

                else:
                    pos += 1 #just skips that

            elif program[pos] == "declarar": #Declaring variables
                varName = program[pos + 1]

                varType, varValue = verifyVarTypeOrValue(program, pos)

                if varValue is None:
                    if isVarDeclared(varName):
                        ...
                    else:
                        variable = {
                            "name": varName,
                            "type": varType,
                            "value": varValue
                        }
                        
                        declaredVars.append(variable)

                        cFile.write(f"\n\t{varType} {varName};")
                        

                else:
                    if isVarDeclared(varName):
                        cFile.write(f"\n\t{varName} = {varValue};")
                        declaredVars[getVarPos(varName)]["value"] = varValue
                       
                    else:
                        variable = {
                            "name": varName,
                            "type": varType,
                            "value": varValue
                        }
                                                
                        declaredVars.append(variable)

                        cFile.write(f"\n\t{varType} {varName} = {varValue};")
                        
            elif program[pos] == "somar": #Similar to sum fn in python/Just sums 2 numbers
                firstNumber = program[pos + 1] #Doesnt matter if its a number or var
                secondNumber = program[pos + 3]

                if isAVar(firstNumber) == -1 and isAVar(secondNumber) == -1: #All variables
                    if isVarDeclared(firstNumber) and isVarDeclared(secondNumber):
                        firstNumber = declaredVars[getVarPos(firstNumber)]["value"]
                        secondNumber = declaredVars[getVarPos(secondNumber)]["value"]

                        try:
                            float(firstNumber)
                            float(secondNumber)

                            result = firstNumber + secondNumber

                            varToStoreTheResult = program[pos + 5]
                            if isVarDeclared(varToStoreTheResult):
                                declaredVars[getVarPos(varToStoreTheResult)]["value"] = result
                                resultVarName = declaredVars[getVarPos(varToStoreTheResult)]["name"]
                                
                                cFile.write(f"\n\t{resultVarName} = {result};")

                            else:
                                ...#Var not declared

                        except:
                            ...#Nao é um numero ou é None                    
    
                    else:
                        ... #Var nao declarada

                elif isAVar(firstNumber) == -1 and isinstance(secondNumber, (int, float)) or isAVar(secondNumber) and isinstance(firstNumber, (int, float)): #one of the numbers is a var
                    ...#Continue



            #Other Functions

            pos += 1

        cFile.write("\n\treturn 0;\n}") #Closing the main function