"""
*	Author: Carl Grissom
*	Filename: encryption.py
*	Date: 07/07/2022
*
*	Description: encryption functions for CS 5732
*
"""

from supportFunction import generate_random_bytes, read_from_file, write_to_file
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


KEY_LENGTH = 32
IV_LENGTH = 16

def encryption_toy():
    """ Toy program that encodes/decodes a message in AES CBC mode.

        Code is pieced together from the cryptography library/ module 
        documentation. 
        Purpose is to get familiar with AES encryption/decryption API.
    """
    key = os.random(32)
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

def encryption_AES(plaintext, key, mode) -> bytes:
    """encrypts message with key in mode"""
    cipher = Cipher(algorithms.AES(key), mode)
    encrypt = cipher.encryptor()
    pad = padding.PKCS7(128).padder()
    message = plaintext.encode()
    padded_data = pad.update(message) + pad.finalize()
    ciphertext = encrypt.update(padded_data) + encrypt.finalize()
    return ciphertext

def decryption_AES(cipherText, key, mode) -> bytes:
    """encrypts message with key in mode"""
    cipher = Cipher(algorithms.AES(key), mode)    
    decrypt = cipher.decryptor()
    padded_data = decrypt.update(ciphertext) + decrypt.finalize()
    unPad = padding.PKCS7(128).unpadder()
    plaintext = unPad.update(padded_data) + unPad.finalize()

    return plaintext

# TODO: write padding function
# TODO: write encryption function
# TODO: write decryption function


if __name__ == "__main__":
    filename = "encryptionReadWrite.dat"
    plaintext = "The secret message!"
    key = generate_random_bytes(KEY_LENGTH)
    iv = generate_random_bytes(IV_LENGTH)
    mode = modes.CBC(iv)

    ciphertext = encryption_AES(plaintext, key, mode)
    print(ciphertext.hex())

    write_to_file(ciphertext, filename, mode='wb')

    fileText = read_from_file(filename, mode='rb')
    print(fileText.hex())
    print(decryption_AES(fileText, key, mode).decode())



