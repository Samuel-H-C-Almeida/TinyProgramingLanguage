import json

#Gets vars from the parser
with open("Parser/varData.json", "r") as readVARS:
    declaredVars = json.load(readVARS)

#Var management-----------------
def getVarType(varName):
    global declaredVars

    for var in declaredVars:
        if var["name"] == varName:
            return var["type"]

def getVarValue(varName):
    global declaredVars
    
    for var in declaredVars:
        if var["name"] == varName:
           return var["value"]


#If..Then..Else Management ----------
def convertCondition(condition): #Following this example: [se] x for maior igual que 12
    condition = condition.split()

    firstPart = condition[0] #x
    lastPart = condition[len(condition)-1] #12
    symbol = condition[2] #in this case is "maior" but it has "igual" after it

    if len(condition) == 5: #Doenst have "igual"
        match symbol:
            case "maior":
                symbol = ">"
                
            case "menor":
                symbol = "<"
                
            case "igual":
                symbol = "=="

            case "diferente":
                symbol = "!="

    else:
        match symbol:
            case "maior":
                symbol = ">="
                
            case "menor":
                symbol = "<="

    return f"{firstPart} {symbol} {lastPart}"

    

"""
def changeVarValue(varName, value):
    global declaredVars

    for var in declaredVars:
        if var["name"] == varName:
            var["value"] == value"""

#Not checking for errors
def convert():
    global declaredVars

    #Gets tokens
    with open("Tokenizer/programTokens.json", "r") as readTOKENS:
        tokens = json.load(readTOKENS)

    with open("ConvertedProgram/result.c", "w") as cFile:

        #can only work on the main func
        cFile.write("//Made with TTM(Type-To-Make) language :D\n")
        cFile.write("#include <stdio.h>\n")
        cFile.write("int main()\n")
        cFile.write("{\n")

        for token in tokens:

            #for now the only function that doesnt follow the pattern is "declarar"
            #so ill use an if statement to convert that
            if token["type"] == "VAR": #declaring a variable
                varType = token["valueType"]
                varName = token["name"]

                if token["value"] is None: #value not assigned
                    match varType:
                        case "VARNUMBER":
                            cFile.write(f'\n\tfloat {varName};')
                        case "VARCHAR":
                            cFile.write(f'\n\tchar {varName};')

                else:
                    varValue = token["value"]
                
                    match varType:
                        case "NUMBER":
                            cFile.write(f'\n\tfloat {varName} = {float(varValue)};')
                        case "CHAR":
                            cFile.write(f'\n\tchar {varName} = "{varValue}";')
                

            match token["name"]: 

                case "mostrar": #printf
                    if token["valueType"] == "VAR": #Its printing the value of a var
                        varName = token["value"]
                                        
                        match getVarType(varName):
                            case "float":
                                cFile.write(f'\n\tprintf("%f", {varName});')
                            case "char":
                                cFile.write(f'\n\tprintf("%c", {varName});')
                    
                    else: #its printing a string
                        cFile.write(f'\n\tprintf("{token["value"]}");')

                case "ler":
                    varName = token["value"]
                    varType = getVarType(varName)

                    match varType:
                        case "float":
                            cFile.write(f'\n\tscanf("%f", &{varName});')
                        case "char":
                            cFile.write(f'\n\tscanf(" %c", &{varName});')

                case "somar":
                    firstNumber = token["value"][0].strip()
                    secondNumber = token["value"][1].strip()
                    varToStoreTheResult = token["value"][2].strip()

                    cFile.write(f"\n\t{varToStoreTheResult} = {firstNumber} + {secondNumber};")
                
                case "subtrair":
                    firstNumber = token["value"][0].strip()
                    secondNumber = token["value"][1].strip()
                    varToStoreTheResult = token["value"][2].strip()

                    cFile.write(f"\n\t{varToStoreTheResult} = {firstNumber} - {secondNumber};")
                
                case "multiplicar":
                    firstNumber = token["value"][0].strip()
                    secondNumber = token["value"][1].strip()
                    varToStoreTheResult = token["value"][2].strip()

                    cFile.write(f"\n\t{varToStoreTheResult} = {firstNumber} * {secondNumber};")
                
                case "dividir":
                    firstNumber = token["value"][0].strip()
                    secondNumber = token["value"][1].strip()
                    varToStoreTheResult = token["value"][2].strip()

                    cFile.write(f"\n\t{varToStoreTheResult} = {firstNumber} / {secondNumber};")

                case "se":
                    condition = convertCondition(token["value"])
                    

                    cFile.write(f"\n\tif ({condition})\n\t{{")

                case "senao":
                    cFile.write(f"\n\t}}")
                    cFile.write(f"\n\telse\n\t{{")

                case "senao se":
                    condition = convertCondition(token["value"])

                    cFile.write(f"\n\t}}")
                    cFile.write(f"\n\telse if ({condition})\n\t{{")

                case "fim se":
                    cFile.write("\n\t}")

                
               
                
                    
                

        #Closing the main func in C file
        cFile.write("\n\treturn 0;\n}")