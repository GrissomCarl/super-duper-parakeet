"""
*	Author: Carl Grissom
*	Filename: interface.py
*	Date: 07/07/2022
*
*	Description: UI interface for CS 5732
*
"""

from tkinter import *
from supportFunction import read_from_file, write_to_file, generate_random_bytes
from encryption import encryption_AES,\
                      decryption_AES,\
                      pad_message,\
                      unpad_message


root = Tk()
root.geometry("600x300")
root.title("CS 5732 Project 2")


# text variables
decryptButtonText = "Decrypt"
writeButtonText = "Modify Settings"
keyGenButtonText = "Generate Key"
enterKeyText = "Enter the Key: "
fileContents = "Settings: "
# filename variable
settingsFile = "settings.dat"


# root variables
key = StringVar(root)
stringSetting = StringVar(root)

# Labels 
settingsTextLabel = Label(root, text=fileContents)
settingsLabel = Label(root, text="")
keyLabel = Label(root, text=enterKey)


# Buttons
decryptButton = Button(root, text= decryptButtonText, command=get_file_contents)
writeButton = Button(root, text=writeButtonText, command=change_file_settings)
quitButton = Button(root, text="Quit", command=root.destroy)

# Entries
keyEntry = Entry(root, textvariable=key)
stringEntry = Entry(root, textvariable=stringSetting)

# placement
keyLabel.grid(row=0,column=0)
keyEntry.grid(row=0, column=1)
settingsTextLabel.grid(row=1, column=0)
# TODO: `settings content`

quitButton.grid(row=4, column=4)

# Functions
def get_file_contents():
  key = keyEntry.get().hex().encode()
  fileByteArray = bytearray(read_from_file(settingsFile, 'rb')) 
  message = decryption_AES(fileByteArray[16:], key, fileByteArray[:15]) 
  plaintext = unpad_message(message)
  settingsContentLabel.config(text=plaintext)
  pass

def get_message():
  return b'Secret message'

def change_file_settings():
  key = keyEntry.get().hex().encode()
  iv = generate_random_bytes(IV)
  plaintext = get_message()
  ciphertext = encryption_AES(plaintext, key, iv)
  message = iv + ciphertext
  write_to_file(message, settingsFile, 'wb')
  pass





if __name__ == "__main__":
    root.mainloop()
