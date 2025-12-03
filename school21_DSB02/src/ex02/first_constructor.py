import sys

class Research:
    def __init__(self):
        if len(sys.argv) == 2:
            self.file_name = sys.argv[1]

    def file_reader(self):
        line = ""
        with open(self.file_name, 'r') as f:
            line = f.readline().strip()
            test = [part.strip() for part in line.split(',')]
            if not(len(test) == 2 and all(test)): raise Exception("Wrong head of file")
            for i in f:
                add = i.strip()
                if add != "0,1" and add != "1,0": raise Exception("Wrong data in file")  
                line += '\n' + add
        return line

def main():
    researcher = Research()
    print(researcher.file_reader())

if __name__ == '__main__':
    main()