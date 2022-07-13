"""
*	Author: Carl Grissom
*	Filename: interface.py
*	Date: 07/07/2022
*
*	Description: UI interface for CS 5732
*
"""

from tkinter import *
from encryption import read_from_file


root = Tk()
root.geometry("600x300")
root.title("CS 5732 Project 2")

fileContents = "File Content is Encrypted"
fileTextLabelName = "File settings: "
enterKey = "Enter the Key: "

key = StringVar(root)

def get_file_contents():
  displayKeyInput()
  content = read_from_file("testFile.dat")
  settingsContentLabel.config(text=content)
  pass

def displayKeyInput():
  keyLabel = Label(root, text=enterKey)
  keyEntry = Entry(root, textvariable=key)

def change_file_settings():
  pass

def change_setting():
  pass


def destroy_read_button():
  readFileButton.pack_forget()
  returnButton.pack()
  pass

def return_read_button():
  readFileButton.pack()
  pass

def displayDestroyButton():
  destroyButton.pack()

settingsFile = "settings.dat"

key = StringVar(root)
fileTextLabel = Label(root, text=fileTextLabelName)
settingsContentLabel = Label(root, text="")
readFileButton = Button(root, text="Read file settings", 
                        command=get_file_contents)
writeFileButton = Button(root, text="Change settings", 
                        command=displayDestroyButton)
quitButton = Button(root, text="Quit", 
                    command=root.destroy)

destroyButton = Button(root, text="Destroy Read Button", 
                        command=destroy_read_button)


returnButton = Button(root, text="Return read button", 
                        command=return_read_button)



fileTextLabel.pack()
settingsContentLabel.pack()
readFileButton.pack()
writeFileButton.pack()
quitButton.pack()


if __name__ == "__main__":
    root.mainloop()
