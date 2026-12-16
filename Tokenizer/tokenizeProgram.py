import json

"""
token = {
    "type": "",
    "name": "",
    "value": "",
    "valueType": "",
    "line": int
}
"""

def tokenize():
    tokens = [] #List to store all the tokens

    with open("CodeEditor/program.txt", "r") as program:
        line = 0
        for instruction in program.readlines():
            tokenType = None
            tokenName = None
            tokenValue = None
            tokenValueType = None
            
            if instruction.strip() == "":
                tokenType = "BLANKSPACE"
                tokenName = None
                tokenValue = None

            elif instruction.startswith("mostrar"): #Similar to printf
                tokenType = "KEYWORD"
                tokenName = "mostrar"

                if instruction.split(" ")[1].startswith('"'): #The message is a string
                    message = instruction.split('"')[1] #"{message}"
                    tokenValue = message

                else: #The message is a variable
                    variable = instruction.split(" ")[1]
                    
                    tokenValue = f"{variable.strip()}"
                    tokenValueType = "VAR"

            elif instruction.startswith("ler"): #scanf in C
                tokenType = "KEYWORD"
                tokenName = "ler"

                variable = instruction.split(" ")[1]

                tokenValue = f"{variable.strip()}"
                tokenValueType = "VAR"

            
            elif instruction.startswith("declarar"):
                variable = instruction.split()[1]
                valueOrType = instruction.split()[3].strip()

                tokenType = "VAR"
                tokenName = variable

                if valueOrType == "numero":
                    tokenValueType = "VARNUMBER"
                    tokenValue = None

                elif valueOrType == "caracter":
                    tokenValueType = "VARCHAR"
                    tokenValue = None

                else:
                    tokenValueType = "NUMBER"
                    tokenValue = valueOrType
                
            elif instruction.startswith("somar") or instruction.startswith("subtrair") or instruction.startswith("multiplicar") or instruction.startswith("dividir"):
                #Takes a list inside tokenValue, regardless of it being a number or a var, it also stores the var to store the result to
                tokenType = "KEYWORD"

                match instruction.split(" ")[0]: #check which operations is
                    case "somar":
                        tokenName = "somar"

                    case "subtrair":
                        tokenName = "subtrair"

                    case "multiplicar":
                        tokenName = "multiplicar"

                    case "dividir":
                        tokenName = "dividir"

        
                tokenValueType = "NUMBER"

                numbersOrVars = []                              #Example: somar x com 3 para resultado
                numbersOrVars.append(instruction.split(" ")[1]) #x
                numbersOrVars.append(instruction.split(" ")[3]) #3
                numbersOrVars.append(instruction.split(" ")[5]) #resultado

                tokenValue = numbersOrVars

            elif instruction.startswith("se "):
                tokenType = "KEYWORD"
                tokenName = "se"

                parts = instruction.split(" ")
                # Slice from index 1 (skips 'se') up to the second-to-last element
                condition = " ".join(parts[1:])
                
                tokenValue = condition

            elif instruction.startswith("entao"):
                tokenType = "KEYWORD"
                tokenName = "entao"

            elif instruction.startswith("senao"):
                tokenType = "KEYWORD"

                if instruction.startswith("senao se"):
                    tokenName = "senao se"

                    parts = instruction.split(" ")
                    # Slice from index 1 (skips 'se') up to the second-to-last element
                    condition = " ".join(parts[2:])
                                    
                    tokenValue = condition

                else:
                    tokenName = "senao"

            elif instruction.startswith("fim se"):
                tokenType = "KEYWORD"
                tokenName = "fim se"



            else: #Not a valid function
                continue

            line += 1
            token = {
                "type": tokenType,
                "name": tokenName,
                "value": tokenValue,
                "valueType": tokenValueType,
                "line": line
            }

            tokens.append(token)

    
    #return tokens
    with open("Tokenizer/programTokens.json", "w") as file:
        json.dump(tokens, file, indent=2)