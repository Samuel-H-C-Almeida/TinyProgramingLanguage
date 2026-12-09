import tkinter as tk
import ttkbootstrap as ttk
from Interpreter.interpreter import interpreter

def runCode():
    #Gets code from textbox
    code = codeInput.get("1.0", "end")

    #Converts to a file
    with open("codeEditor/program.txt", "w") as file:
        file.write(code)

    #Sends it to the Interpreter
    interpreter() #Gets the program and converts it
        


window = ttk.Window(themename="darkly")
window.title("TTM - Code Editor")
window.geometry("1280x720")
window.resizable(False, False)

codeInput = tk.Text(window,
                    width=150,
                    height=40)
codeInput.grid(row=0, column=0, padx=10, pady=30)

runButton = tk.Button(window,
                      text="Run Code",
                      command=runCode)
runButton.grid(row=0, column=1)


window.mainloop()