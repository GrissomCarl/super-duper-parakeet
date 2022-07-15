"""
*	Author: Carl Grissom
*	Filename: interface.py
*	Date: 07/07/2022
*
*	Description: UI interface for CS 5732
*
"""

from tkinter import *
from supportFunction import *
from encryption import *


# Functions
def get_file_contents():
    key = bytes.fromhex(keyEntry.get())
    fileByteArray = bytearray(read_from_file(settingsFile, 'rb'))
    
    message = decryption_AES(fileByteArray[16:], key, fileByteArray[:16])
    
    plaintext = unpad_message(message).decode()
    
    s1, s2, s3 = plaintext.split(',')
    stringSetting.set(s1)
    intSetting.set(int(s2))
    doubleSetting.set(float(s3))
    pass


def get_message():
  message = f'{stringSetting.get()}, {intSetting.get()}, {doubleSetting.get()}'
  print(message)
  return message.encode()

def reset_message():
  stringSetting.set("")
  intSetting.set("")
  doubleSetting.set("")
  


def change_file_settings():
    key = bytes.fromhex(keyEntry.get())
    iv = generate_random_bytes(IV_LENGTH)
    
    plaintext = pad_message(get_message())
    
    ciphertext = encryption_AES(plaintext, key, iv)
    
    message = iv + ciphertext
    write_to_file(message, settingsFile, 'wb')
    
    reset_message()
    pass

def gen_new_key():
  keyGen = generate_random_bytes(KEY_LENGTH)
  keyGen = keyGen.hex()
  genKey.set(keyGen)
  

root = Tk()
root.title("CS 5732 Project 2")
root.config(bg="white")

keyLength = 65

# text variables
decryptButtonText = "Read Settings"
writeButtonText = "Change Settings"
keyGenButtonText = "Generate Key"
enterKeyText = "Enter the Key: "
settingsText = "Settings: "

# filename variable
settingsFile = "settings.dat"


# root variables
key = StringVar()
genKey = StringVar()
genKey.set("")
stringSetting = StringVar()
stringSetting.set("Settings file is Encrypted")
intSetting = IntVar(root)
doubleSetting = DoubleVar()


# Labels
keyLabel = Label(root, text= enterKeyText)
settingsTextLabel = Label(root, text= settingsText)
stringSettingsLabel = Label(root, text= "String: ")
intSettingsLabel = Label(root, text= "Int: ")
doubleSettingsLabel = Label(root, text= "Double: ")

# Buttons
decryptButton = Button(root, text=decryptButtonText, command=get_file_contents)
writeButton = Button(root, text=writeButtonText, command=change_file_settings)
keyGenButton = Button(root, text=keyGenButtonText, command=gen_new_key)
quitButton = Button(root, text="Quit", command=root.destroy)


# Entries
keyEntry = Entry(root, textvariable=key, width=keyLength)
#stringEntry = Entry(root, textvariable=stringSetting)
stringSettingsEntry = Entry(root, textvariable=stringSetting)
intSettingsEntry = Entry(root, textvariable=intSetting)
doubleSettingsEntry = Entry(root, textvariable=doubleSetting)
genKeyEntry = Entry(root, textvariable=genKey, width=keyLength, state="readonly")


# placement
keyLabel.grid(row=0, column=0, pady=5, padx = 10)
keyEntry.grid(row=0, column=1, columnspan=3, pady=5, padx = 10)
settingsTextLabel.grid(row=2, column=0, pady=5, padx = 10)

stringSettingsLabel.grid(row=3, column=0, pady=5, padx = 10)
intSettingsLabel.grid(row=4, column=0, pady=5, padx = 10)
doubleSettingsLabel.grid(row=5, column=0, pady=5, padx = 10)
stringSettingsEntry.grid(row= 3, column=1, pady=5, padx = 10)
intSettingsEntry.grid(row= 4, column=1, pady=5, padx = 10)
doubleSettingsEntry.grid(row= 5, column=1, pady=5, padx = 10)
genKeyEntry.grid(row=7, column=1, columnspan=3, pady=0, padx = 10)

keyGenButton.grid(row=7, column=0, pady=10, padx = 10)
decryptButton.grid(row=6, column=0, pady=10, padx = 10)
writeButton.grid(row=6, column=1, pady=10, padx = 10 )
quitButton.grid(row=8, column=3, sticky=SE, pady=5, padx = 10)


if __name__ == "__main__":
    root.mainloop()
