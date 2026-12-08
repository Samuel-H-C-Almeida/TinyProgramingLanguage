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
        return "int", int(value)
    except:
        try:
            value = float(valueOrType)
            return "float", float(value)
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

    with open("ConvertedProgram/result.c", "w") as cFile:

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
                varToStoreTheResult = program[pos + 5]

                if isVarDeclared(firstNumber): #first number is a var
                    firstNumber = declaredVars[getVarPos(firstNumber)]["value"] 

                if isVarDeclared(secondNumber):
                    secondNumber = declaredVars[getVarPos(secondNumber)]["value"]

                try:
                    firstNumber = float(firstNumber) #even if its an int, float already covers that
                    secondNumber = float(secondNumber)

                    result = firstNumber + secondNumber
                    resultVarName = declaredVars[getVarPos(varToStoreTheResult)]["name"]

                    cFile.write(f"\n\t{resultVarName} = {result};")

                    declaredVars[getVarPos(varToStoreTheResult)]["value"] = result
                
                except:
                    ... #Not dealing with errors here

            elif program[pos] == "subtrair": #Similar to sum fn in python/Just sums 2 numbers
                firstNumber = program[pos + 1] #Doesnt matter if its a number or var
                secondNumber = program[pos + 3]
                varToStoreTheResult = program[pos + 5]

                if isVarDeclared(firstNumber): #first number is a var
                    firstNumber = declaredVars[getVarPos(firstNumber)]["value"] 

                if isVarDeclared(secondNumber):
                    secondNumber = declaredVars[getVarPos(secondNumber)]["value"]

                try:
                    firstNumber = float(firstNumber) #even if its an int, float already covers that
                    secondNumber = float(secondNumber)

                    result = firstNumber - secondNumber
                    resultVarName = declaredVars[getVarPos(varToStoreTheResult)]["name"]

                    cFile.write(f"\n\t{resultVarName} = {result};")

                    declaredVars[getVarPos(varToStoreTheResult)]["value"] = result
                
                except:
                    ... #Not dealing with errors here

            elif program[pos] == "multiplicar": #Similar to sum fn in python/Just sums 2 numbers
                firstNumber = program[pos + 1] #Doesnt matter if its a number or var
                secondNumber = program[pos + 3]
                varToStoreTheResult = program[pos + 5]

                if isVarDeclared(firstNumber): #first number is a var
                    firstNumber = declaredVars[getVarPos(firstNumber)]["value"] 

                if isVarDeclared(secondNumber):
                    secondNumber = declaredVars[getVarPos(secondNumber)]["value"]

                try:
                    firstNumber = float(firstNumber) #even if its an int, float already covers that
                    secondNumber = float(secondNumber)

                    result = firstNumber * secondNumber
                    resultVarName = declaredVars[getVarPos(varToStoreTheResult)]["name"]

                    cFile.write(f"\n\t{resultVarName} = {result};")

                    declaredVars[getVarPos(varToStoreTheResult)]["value"] = result
                
                except:
                    ... #Not dealing with errors here
            
            elif program[pos] == "dividir": #Similar to sum fn in python/Just sums 2 numbers
                firstNumber = program[pos + 1] #Doesnt matter if its a number or var
                secondNumber = program[pos + 3]
                varToStoreTheResult = program[pos + 5]

                if isVarDeclared(firstNumber): #first number is a var
                    firstNumber = declaredVars[getVarPos(firstNumber)]["value"] 

                if isVarDeclared(secondNumber):
                    secondNumber = declaredVars[getVarPos(secondNumber)]["value"]

                try:
                    firstNumber = float(firstNumber) #even if its an int, float already covers that
                    secondNumber = float(secondNumber)

                    result = firstNumber / secondNumber
                    resultVarName = declaredVars[getVarPos(varToStoreTheResult)]["name"]

                    cFile.write(f"\n\t{resultVarName} = {result};")

                    declaredVars[getVarPos(varToStoreTheResult)]["value"] = result
                
                except:
                    ... #Not dealing with errors here

            #Other Functions

            pos += 1

        cFile.write("\n\treturn 0;\n}") #Closing the main function