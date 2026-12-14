#from Tokenizer.getProgram import getProgram
from Tokenizer.converter import convert
from Tokenizer.tokenizeProgram import tokenize
from Parser.checkErrors import checkErrors

def interpreter():
    #Getting the code to work with
    #program = getProgram()
    tokenize()

    #Checking for errors, parsing / in this case it will only store variables
    checkErrors()

    #Converting the TTM(Type to make) code into C
    convert()