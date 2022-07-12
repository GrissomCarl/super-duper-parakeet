"""
  Author: Carl Grissom
  Filename: supportFunction.py
  Date: 07/12/2022

  Description:  
"""

import os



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





if __name__=='__main__':
  pass