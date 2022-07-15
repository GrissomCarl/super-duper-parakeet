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


def write_to_file(message, filename: str, mode='w') -> bool:
    """write message to filename returns bytes written"""
    noErrors = True
    try:
        with open(filename, mode) as file:
            file.write(message)
    except (OSError, TypeError) as e:
        print(e)
        noErrors = False
    finally:
        return noErrors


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


if __name__ == '__main__':
    pass
