from Tokenizer.getProgram import getProgram
from Tokenizer.convertProgram import convert
from Parser.checkErrors import checkerrors

def interpreter():
    #Getting the code to work with
    program = getProgram()

    #Checks errors
    checkerrors(program)

    #Converting the TTM(Type to make) code into C
    convert(program)