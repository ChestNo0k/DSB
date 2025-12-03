import sys
from random import randint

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
    
    def save_file(self, data, file_name, file_type='txt'):
        with open(file_name + '.' + file_type, 'w') as f:
            f.write(data)

    class Calculations:
        def __init__(self, data):
            self.data = data
        def counts(data):
            head, tail = 0, 0
            for i in data:
                head += i[0]
                tail += i[1]
            return (head, tail)

        def fractions(data):
            sum_of_tries = data[0] + data[1]
            return (data[0] / sum_of_tries * 100, data[1] / sum_of_tries * 100)
        
    class Analytics(Calculations):
        def predict_random(count_of_samples):
            array = []
            for i in range(count_of_samples):
                coin = randint(0, 1)
                array.append([coin, 1 - coin])
            return array
        def predict_last(data):
            return data[-1]