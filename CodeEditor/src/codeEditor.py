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

#Highlighting words like in a vsCode for example
wordsToHighlight = {
    "mostrar": "red",
    "declarar": "blue",
    "ler": "red",
    "somar": "green",
    "subtrair": "green",
    "multiplicar": "green",
    "dividir": "green"
}

def highlightKeyWords(event):
    for word in wordsToHighlight:
        codeInput.tag_remove(word, "1.0", tk.END)

        pos = "1.0"

        while True:
            pos = codeInput.search(word, pos, stopindex="end", nocase=True)

            if not pos:
                break

            end = f"{pos}+{len(word)}c"
            codeInput.tag_add(word, pos, end)
            pos = end

    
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

#Changes the Font color of the keywords such as mostrar, ler, etc
for word, color in wordsToHighlight.items():
    codeInput.tag_configure(word, foreground=color, font=codeInputFont)

codeInput.bind("<KeyRelease>", highlightKeyWords)

runButton = tk.Button(window,
                      text="Run",
                      command=runCode,
                      font=("Arial", 12,"bold"))


runButton.grid(row=1, column=2)
codeInput.grid(row=1, column=1, padx=10, pady=30)


window.mainloop()