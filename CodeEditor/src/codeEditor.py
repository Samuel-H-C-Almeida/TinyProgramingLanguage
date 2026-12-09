import tkinter as tk
import ttkbootstrap as ttk
from tkinter import font
from Interpreter.interpreter import interpreter

BACKGROUND_COLOR = "gray13"
FONT_COLOR = "white"


def runCode():
    #Gets code from textbox
    code = codeInput.get("1.0", "end")

    #Converts to a file
    with open("CodeEditor/program.txt", "w") as file:
        file.write(code)

    #Sends it to the Interpreter
    interpreter() #Gets the program and converts it
        

window = ttk.Window(themename="darkly")
window.title("TTM - Code Editor")
window.geometry("1280x720")
#window.resizable(False, False)

mainZone = tk.Frame(window)
mainZone.grid(row=0, column=0, sticky="nsew")

mainZone.columnconfigure(1, weight=1)
mainZone.rowconfigure(1, weight=2)

codeInputFont = font.Font(family="Arial",
                          size=15)


codeInput = tk.Text(window,
                    bg=BACKGROUND_COLOR,
                    fg=FONT_COLOR,
                    font=codeInputFont)
codeInput.configure(insertbackground="white") #make the type cursor white

runButton = tk.Button(window,
                      text="Run",
                      command=runCode,
                      font=("Arial", 12,"bold"))


runButton.grid(row=1, column=2)
codeInput.grid(row=1, column=1, padx=10, pady=30)


window.mainloop()