import sys

class Research:
    def __init__(self):
        if len(sys.argv) == 2:
            self.file_name = sys.argv[1]

    def file_reader(self, has_header=True):
        array = []
        with open(self.file_name, 'r') as f:
            if has_header:
                test = [part.strip() for part in f.readline().strip().split(',')]
                if not(len(test) == 2 and all(test)): raise Exception("Wrong head of file")
            for i in f:
                add = i.strip()
                if add != "0,1" and add != "1,0": raise Exception("Wrong data in file")  
                array.append(list(map(int, add.split(','))))
        return array
    class Calculations:
        def counts(data):
            head, tail = 0, 0
            for i in data:
                head += i[0]
                tail += i[1]
            return (head, tail)

        def fractions(data):
            sum_of_tries = data[0] + data[1]
            return (data[0] / sum_of_tries * 100, data[1] / sum_of_tries * 100)
def main():
    researcher = Research()
    data = researcher.file_reader() 
    count = researcher.Calculations.counts(data)
    fract = researcher.Calculations.fractions(count) 
    print(data)
    print(*count)
    print(*fract)

if __name__ == '__main__':
    main()