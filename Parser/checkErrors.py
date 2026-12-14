import json

#For now it will only store vars in the varData.json file

def checkErrors():
    declaredVars = []
    
    with open("CodeEditor/program.txt") as program:
        for instruction in program.readlines():

            if instruction.startswith("declarar"):
                name = instruction.split(" ")[1]
                value = instruction.split(" ")[3].strip()
                varType = None

                if isinstance(value, (int, float)):
                    varType = "float"
                else:
                    match value:
                        case "numero":
                            varType = "float"
                        case "caracter":
                            varType = "char"

                    value = None

                var = {
                    "name": name,
                    "type": varType,
                    "value": value
                }
                declaredVars.append(var)

    with open("Parser/varData.json", "w") as varData:
        json.dump(declaredVars, varData, indent=2)
checkErrors()
            