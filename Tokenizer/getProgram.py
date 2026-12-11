def getProgram():

    #This list will store the final program after parsing
    programList = []


    with open("CodeEditor/program.txt", "r") as program:
        for line in program.readlines():
            if line == "":
                continue

            if line.startswith("!"): #Its a comment, just to know what it is
                continue

            #For now the print will only display strings written inside the brackets
            elif line.startswith("mostrar"): #Similar to printf
                instruction = "mostrar" # or line.split(" ")[0]

                if line.split(" ")[1].startswith('"'): #The message is a string                
                    message = line.split('"')[1] #"{message}"

                    programList.append(instruction.strip())
                    programList.append(f'"{message.strip()}"')

                else: #The message is a variable
                    variable = line.split(" ")[1]
                    
                    programList.append(instruction.strip())
                    programList.append(variable.strip())


            elif line.startswith("ler"): #scanf
                instruction = "ler"
                variable = line.split(" ")[1]

                programList.append(instruction.strip())
                programList.append(variable.strip())

            elif line.startswith("declarar"): #Declaring a variable
                parts = line.split(" ")

                for part in parts:
                    programList.append(part.strip())

            elif line.startswith("somar") or line.startswith("subtrair") or line.startswith("multiplicar") or line.startswith("dividir"): #any aritmethic operation
                parts = line.split(" ")
                
                for part in parts:
                    programList.append(part.strip())

            elif line.startswith("se") or line.startswith("entao") or line.startswith("senao"): #if then else
                parts = line.split(" ")
                                
                for part in parts:
                    programList.append(part.strip())

            #Other Functions
        
        return programList



            