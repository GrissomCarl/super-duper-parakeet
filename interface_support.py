"""
  Author: Carl Grissom
  Filename: interface_support.py
  Date: 07/14/2022

  Description: 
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


def change_file_settings():
    key = bytes.fromhex(keyEntry.get())
    iv = generate_random_bytes(IV_LENGTH)
    plaintext = pad_message(get_message())
    ciphertext = encryption_AES(plaintext, key, iv)
    message = iv + ciphertext
    write_to_file(message, settingsFile, 'wb')
    pass

def gen_new_key():
  keyGen = generate_random_bytes(KEY_LENGTH)
  keyGen = keyGen.hex()
  genKeyLabel.config(text=keyGen)

root = Tk()
root.title("CS 5732 Project 2")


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
genKeyLabel = Label(root, text= "")

# Buttons
decryptButton = Button(root, text=decryptButtonText, command=get_file_contents)
writeButton = Button(root, text=writeButtonText, command=change_file_settings)
keyGenButton = Button(root, text=keyGenButtonText, command=gen_new_key)
quitButton = Button(root, text="Quit", command=root.destroy)


# Entries
keyEntry = Entry(root, textvariable=key, width=35)
#stringEntry = Entry(root, textvariable=stringSetting)
stringSettingsEntry = Entry(root, textvariable=stringSetting)
intSettingsEntry = Entry(root, textvariable=intSetting)
doubleSettingsEntry = Entry(root, textvariable=doubleSetting)


if __name__=='__main__':
  pass