"""
*	Author: Carl Grissom
*	Filename: encryption.py
*	Date: 07/07/2022
*
*	Description: encryption functions for CS 5732
*
"""

import os
from tkinter import *
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def encryption_toy():
    """ Toy program that encodes/decodes a message in AES CBC mode.

        Code is pieced together from the cryptography library/ module 
        documentation. 
        Purpose is to get familiar with AES encryption/decryption API.
    """

    iv = os.urandom(16)

    message = b'hello taco breath salad has the world burned down'

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))

    encrypter = cipher.encryptor()
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(message) + padder.finalize()
    print(padded_data)
    ciphertext = encrypter.update(padded_data) + encrypter.finalize()
    print(ciphertext)
    decyryptor = cipher.decryptor()
    padded_data = decyryptor.update(ciphertext)
    unpadder = padding.PKCS7(128).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()
    print(data)


def generate_random_bytes(numByte: int) -> bytes:
    """Generates and returns x random bytes"""
    return os.urandom(numByte)


def write_to_file(message: bytes, filename: str, mode='wb') -> int:
    """write message to filename returns bytes written"""
    if mode == 'wb':
        message = message.encode()
    try:
        with open(filename, mode) as file:
            bytesWritten = file.write(message)
    except (OSError, TypeError) as e:
        print(e)
        bytesWritten = 0

    finally:
        return bytesWritten


def read_from_file(filename: str, mode='r', bytes=-1):
    """reads from file return based on file mode"""
    message = ""
    try:
        with open(filename, mode) as file:
            message = file.read(bytes)
    except FileNotFoundError as e:
        print(e)
    except OSError as e:
        print(e)
    finally:
        return message


def toy_read_write():
    message = "test message"
    filename = "testFile.dat"
    fileContent = read_from_file(filename)
    numBytes = write_to_file(message, filename)
    print(f'number of bytes written {numBytes}')
    fileContent = read_from_file(filename)
    print(fileContent)

# TODO: write padding function
# TODO: write encryption function
# TODO: write decryption function
# TODO: write UI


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
