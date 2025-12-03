import sys

def main():
    if len(sys.argv) != 4:
        raise Exception("Expected three argument")
    if sys.argv[1] == 'encode': encode()
    elif sys.argv[1] == 'decode': decode()
    else: raise Exception(f"Wrong command \"{sys.argv[1]}\"")

def encode():
    code_val = int(sys.argv[3])
    for i in sys.argv[2]:
        if 'A' <= i <= 'Z':
            print(chr(((ord(i) - 65 + code_val) % 26) + 65), end='')
        elif 'a' <= i <= 'z':
            print(chr(((ord(i) - 97 + code_val) % 26) + 97), end='')
        elif 'а' <= i <= 'я' or 'А' <= i <= 'Я':
            raise Exception('Cyrillic symbol')
        else:
            print(i, end='')
def decode():
    code_val = 26 - (int(sys.argv[3]) % 26)
    for i in sys.argv[2]:
        if 'A' <= i <= 'Z':
            print(chr(((ord(i) - 65 + code_val) % 26) + 65), end='')
        elif 'a' <= i <= 'z':
            print(chr(((ord(i) - 97 + code_val) % 26) + 97), end='')
        elif 'а' <= i <= 'я' or 'А' <= i <= 'Я':
            raise Exception('Cyrillic symbol')
        else:
            print(i, end='')
if __name__ == "__main__":
    main()