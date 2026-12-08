from Tokenizer.getProgram import getProgram
from Tokenizer.convertProgram import convert

#Getting the code to work with
program = getProgram()

#Converting the TTM(Type to make) code into C
convert(program)