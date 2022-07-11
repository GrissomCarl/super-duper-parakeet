"""
*	Author: Carl Grissom
*	Filename: encryption.py
*	Date: 07/07/2022
*
*	Description: encryption functions for CS 5732
*
"""

import os
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes 

def encryption_toy():
  """ Toy program that encodes/decodes a message in AES CBC mode.
  
      Code is pieced together from the cryptography library/ module 
      documentation. 
      Purpose is to get familiar with AES encryption/decryption API.
  """
  
  key = os.urandom(16)
  iv = os.urandom(16)

  message = b'hello taco breath salad has the world burned down the wold is a scary palace'

  cipher = Cipher(algorithms.AES(key), modes.CBC(iv) )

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