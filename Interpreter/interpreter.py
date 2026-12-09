from Tokenizer.getProgram import getProgram
from Tokenizer.convertProgram import convert
from Parser.checkErrors import checkErrors

def interpreter():
    #Getting the code to work with
    program = getProgram()

    #Checking for errors, parsing
    checkErrors(program)

    #Converting the TTM(Type to make) code into C
    convert(program)