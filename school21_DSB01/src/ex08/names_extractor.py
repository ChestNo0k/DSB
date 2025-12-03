import sys

def main():
    if len(sys.argv) != 2:
        raise Exception("Expected one argument")
    data = []
    with open(sys.argv[1], 'r') as file:
        for i in file:
            name, surname, email = *i.split('@')[0].split('.'), i 
            data.append([name.capitalize(), surname.capitalize(), email]) # name, surname, email
    with open("employees.tsv", 'w') as file:
        file.write("Name\tSurname\tE-main\n")
        for i in data:
            file.write('\t'.join(i))

if __name__ == "__main__":
    main()