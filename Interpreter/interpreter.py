from Tokenizer.getProgram import getProgram
from Tokenizer.convertProgram import convert
<<<<<<< HEAD
from Parser.checkErrors import checkerrors
=======
from Parser.checkErrors import checkErrors
>>>>>>> 9cae7a49a0ec35fce0a7035059bf608ec6129fc5

def interpreter():
    #Getting the code to work with
    program = getProgram()

<<<<<<< HEAD
    #Checks errors
    checkerrors(program)
=======
    #Checking for errors, parsing
    checkErrors(program)
>>>>>>> 9cae7a49a0ec35fce0a7035059bf608ec6129fc5

    #Converting the TTM(Type to make) code into C
    convert(program)