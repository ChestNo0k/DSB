import sys
from random import randint
import logging
import requests

class Research:
    def __init__(self):
        logging.basicConfig(level=logging.DEBUG, format="%(asctime)s,%(msecs)03d %(message)s", datefmt='%Y-%m-%d %H:%M:%S', filename='analytics.log', filemode='w+')
        self.logger = logging.getLogger('logger')
        self.logger.info(f"Creating an instance of a class {self.__class__.__name__}")
        if len(sys.argv) == 2:
            self.file_name = sys.argv[1]
        else:
            self.logger.critical("ERROR: too much arguments")
            raise Exception("Too much arguments")
        
    def telegram_report(self, is_error, bot_token, chat_id):
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": "The report has been successfully created" if not is_error else "The report hasn’t been created due to an error"
        }
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            self.logger.info("Post created succesful")
        except requests.exceptions.RequestException:
            self.logger.error("ERROR: post does not make")

    def file_reader(self, has_header=True):
        array = []
        with open(self.file_name, 'r') as f:
            if has_header:
                test = [part.strip() for part in f.readline().strip().split(',')]
                if not(len(test) == 2 and all(test)):
                    self.logger.critical("ERROR: wrong header in file")
                    raise Exception("Wrong head of file")
            for i in f:
                add = i.strip()
                if add != "0,1" and add != "1,0":
                    self.logger.critical("ERROR: wrong data in file")
                    raise Exception("Wrong data in file")  
                array.append(list(map(int, add.split(','))))
        self.logger.info("Read data from file")
        return array
    
    def save_file(self, data, file_name, file_type='txt'):
        with open(file_name + '.' + file_type, 'w') as f:
            f.write(data)
        self.logger.info("Write data into file")

    class Calculations:
        def __init__(self, data):
            logging.basicConfig(level=logging.DEBUG, format="%(asctime)s,%(msecs)03d %(message)s", datefmt='%Y-%m-%d %H:%M:%S', filename='analytics.log', filemode='w+')
            self.logger = logging.getLogger('logger')
            self.logger.info(f"Creating an instance of a class {self.__class__.__name__}")
            self.data = data
        def counts(self, data):
            head, tail = 0, 0
            for i in self.data:
                head += i[0]
                tail += i[1]
            self.logger.info("Count heads and tails")
            return (head, tail)

        def fractions(self, data):
            sum_of_tries = data[0] + data[1]
            self.logger.info("Сalculate the percentage of tails and headers")
            return (data[0] / sum_of_tries * 100, data[1] / sum_of_tries * 100)
        
    class Analytics(Calculations):
        def predict_random(self, count_of_samples):
            array = []
            for i in range(count_of_samples):
                coin = randint(0, 1)
                array.append([coin, 1 - coin])
            self.logger.info("Predict headers and tails")
            return array
        def predict_last(self, data):
            self.logger.info("Predict last")
            return data[-1]

