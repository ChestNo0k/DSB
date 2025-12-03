import os

def main():
    value = os.environ.get('VIRTUAL_ENV', "Virtual env in not using now")  
    if value != "Virtual env in not using now":
        print(value)
    else:
        print(value)

if __name__ == '__main__':
    main()