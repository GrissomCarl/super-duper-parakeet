"""
*	Author: Carl Grissom
*	Filename: interface.py
*	Date: 07/07/2022
*
*	Description: UI interface for CS 5732
*
"""


from interface_support import *


# placement
keyLabel.grid(row=0, column=0, pady=5, padx = 10)
keyEntry.grid(row=0, column=1, columnspan=3, pady=5, padx = 10)
settingsTextLabel.grid(row=2, column=0, pady=5, padx = 10)
genKeyLabel.grid(row=7, column=1, columnspan=3, pady=0, padx = 10)

stringSettingsLabel.grid(row=3, column=0, pady=5, padx = 10)
intSettingsLabel.grid(row=4, column=0, pady=5, padx = 10)
doubleSettingsLabel.grid(row=5, column=0, pady=5, padx = 10)
stringSettingsEntry.grid(row= 3, column=1, pady=5, padx = 10)
intSettingsEntry.grid(row= 4, column=1, pady=5, padx = 10)
doubleSettingsEntry.grid(row= 5, column=1, pady=5, padx = 10)

keyGenButton.grid(row=7, column=0, pady=10, padx = 10)
decryptButton.grid(row=6, column=0, pady=10, padx = 10)
writeButton.grid(row=6, column=1, pady=10, padx = 10 )
quitButton.grid(row=8, column=3, sticky=SE, pady=5, padx = 10)

key.set('HEX Values')

cipherKey = '0x2b677c2feb15ba12863ced723bceac56'

if __name__ == "__main__":
    root.mainloop()
