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


fileContents = "File Content is Encrypted"

def get_file_contents():
  content = read_from_file("testFile.dat")
  settingsContentLabel.config(text=content)
  pass

def change_file_settings():
  pass

def change_setting():
  pass


def destroy_read_button():
  readFileButton.destroy()
  pass

settingsFile = "settings.dat"

root = Tk()
root.geometry("600x300")
root.title("CS 5732 Project 2")

key = StringVar(root)
settingsValue = "File settings: "
settingsLabel = Label(root, text=settingsValue)
settingsContentLabel = Label(root, text="")
readFileButton = Button(root, text="Read file settings", 
                        command=get_file_contents)
writeFileButton = Button(root, text="Change settings", 
                        command=destroy_read_button)
quitButton = Button(root, text="Quit", 
                    command=root.destroy)

settingsLabel.grid(row=0, column=0)
settingsContentLabel.grid(row=0,column=1)
readFileButton.grid(row=1, column=1)
writeFileButton.grid(row=1, column=2)
quitButton.grid(row=5, column=6)


if __name__ == "__main__":
    root.mainloop()
